require "zlib"
require "json"
require "csv"
require "fileutils"

source = "work/pokemon-z/craft-audit/Scripts.rxdata"
output_dir = "work/pokemon-z/craft-audit"
unless File.file?(source)
  abort("Temporary Scripts.rxdata is missing.")
end

entries = Marshal.load(File.binread(source))
unless entries.is_a?(Array)
  abort("Unexpected Scripts.rxdata structure; expected an Array.")
end

keywords = /RECETAS_CRAFTEO|pbItemCrafter|pbCraftItem|canCraft\\?|craft|crafting|recipe|receta|fabric|ingredien|material|pok[eé]ball|pokeball|crear|creaci[oó]n/i
results = []
craft_progression_references = []
entries.each do |entry|
  next unless entry.is_a?(Array) && entry.length >= 3
  id, name, compressed = entry[0], entry[1], entry[2]
  next unless compressed.is_a?(String)
  code = begin
    Zlib::Inflate.inflate(compressed)
  rescue Zlib::Error
    compressed
  end
  next unless code.is_a?(String)
  lines = code.force_encoding("UTF-8").scrub.split("\n")
  lines.each_with_index do |line, index|
    if line.match?(/RECETAS_CRAFTEO/i)
      craft_progression_references << {
        "script_id" => id,
        "script_name" => name.to_s,
        "line" => index + 1,
        "code" => line.strip[0, 1000]
      }
    end
  end
  hits = []
  current_scope = nil
  lines.each_with_index do |line, index|
    if line =~ /^\s*(class|module|def)\s+(.+)/
      current_scope = "#{$1} #{$2.strip[0,120]}"
    end
    next unless line.match?(keywords)
    hits << {
      "line" => index + 1,
      "scope" => current_scope,
      "keywords" => line.scan(keywords).uniq
    }
  end
  unless hits.empty?
    results << {
      "script_id" => id,
      "script_name" => name.to_s,
      "source_line_count" => lines.length,
      "match_count" => hits.length,
      "matches" => hits
    }
  end
end

# Extract actionable runtime evidence from the dedicated Crafteo script without publishing the raw Scripts.rxdata.
# The source archive is downloaded using the pinned fallback when push events have no workflow inputs.
# Empty push-event size inputs also fall back to the standard 2 GB limit.
craft_entry = entries.find { |entry| entry.is_a?(Array) && entry[1].to_s.downcase == "crafteo" }
craft_code = nil
craft_runtime_methods = {}
craft_item_refs = []
craft_structural_lines = []
if craft_entry && craft_entry[2].is_a?(String)
  craft_code = begin
    Zlib::Inflate.inflate(craft_entry[2])
  rescue Zlib::Error
    craft_entry[2]
  end
  craft_lines = craft_code.to_s.force_encoding("UTF-8").scrub.split("\n")

  # Keep every method in Crafteo, not only the two entry points. Recipe
  # definitions and material checks may live in helpers such as canCraft?.
  current_method = nil
  craft_lines.each_with_index do |line, index|
    if line =~ /^\s*def\s+([\w!?=]+)/
      if current_method
        current_method["end_line"] = index
        craft_runtime_methods[current_method["name"]] = current_method
      end
      current_method = {
        "name" => $1,
        "start_line" => index + 1,
        "code" => [line]
      }
    elsif current_method
      current_method["code"] << line
    end

    if line.match?(/RECETAS_CRAFTEO|stock|canCraft\?|PBItems::|pbQuantity|pbDeleteItem|pbStoreItem|pbHasItem|pbReceiveItem|itemname|material|ingredien/i)
      craft_structural_lines << { "line" => index + 1, "code" => line.strip }
    end
  end
  if current_method
    current_method["end_line"] = craft_lines.length
    craft_runtime_methods[current_method["name"]] = current_method
  end
  craft_item_refs = craft_code.scan(/PBItems::([A-Z0-9_]+)/).flatten.uniq.sort
end

items_path = File.join(output_dir, "items.txt")
item_lines = File.readlines(items_path, chomp: true, encoding: "bom|utf-8")
ingredient_lines = item_lines.each_with_index.filter_map do |line, index|
  next unless line.match?(/ingredient|ingrediente|material|fabric|craft|receta/i)
  { "line" => index + 1, "entry" => line[0, 300] }
end

# Resolve item constants used by the runtime craft code against PBS items.txt.
# Pokémon Z PBS items.txt is a CSV table: ID, internal name, display name, ...
pbs_item_names = {}
item_lines.each do |line|
  fields = CSV.parse_line(line)
  next unless fields && fields.length >= 3
  internal = fields[1].to_s.strip
  display = fields[2].to_s.strip
  pbs_item_names[internal] = display unless internal.empty?
end

craft_item_catalog = craft_item_refs.map do |internal|
  { "internal_name" => internal, "display_name" => pbs_item_names[internal] }
end

# Convert the 50 stock.push recipe declarations into structured, named records.
craft_recipes = []
recipe_code = craft_runtime_methods.dig("pbItemCrafter", "code") || []
current_recipe = nil
recipe_code.each_with_index do |line, index|
  if match = line.match(/if \$game_variables\[RECETAS_CRAFTEO\]\s*>=\s*(\d+)/)
    current_recipe = {
      "unlock_value" => match[1].to_i,
      "source_line" => index + craft_runtime_methods.dig("pbItemCrafter", "start_line").to_i,
      "output_internal_name" => nil,
      "ingredients" => []
    }
  elsif current_recipe && (match = line.match(/stock\.push\(\[:([A-Za-z0-9_]+),\[/))
    current_recipe["output_internal_name"] = match[1]
  elsif current_recipe && (match = line.match(/:([A-Z][A-Z0-9_]*),\s*(\d+)/))
    current_recipe["ingredients"] << {
      "internal_name" => match[1],
      "display_name" => pbs_item_names[match[1]],
      "quantity" => match[2].to_i
    }
  elsif current_recipe && line.strip == "end" && current_recipe["output_internal_name"]
    current_recipe["output_display_name"] = pbs_item_names[current_recipe["output_internal_name"]]
    craft_recipes << current_recipe
    current_recipe = nil
  end
end

berry_path = File.join(output_dir, "berryplants.txt")
berry_count = File.file?(berry_path) ? File.readlines(berry_path).length : 0

payload = {
  "source" => "Pokémon Z v2.19.0 Scripts.rxdata and PBS item data",
  "scripts_total" => entries.length,
  "scripts_with_craft_keyword_matches" => results.length,
  "craft_related_script_candidates" => results,
  "pbs_item_entries_with_ingredient_or_craft_terms" => ingredient_lines,
  "berryplant_entries" => berry_count,
  "craft_runtime_methods" => craft_runtime_methods,
  "craft_structural_lines" => craft_structural_lines,
  "craft_item_constants" => craft_item_catalog,
  "craft_recipes" => craft_recipes,
  "craft_recipe_count" => craft_recipes.length,
  "craft_progression_references" => craft_progression_references,
  "raw_scripts_committed" => false,
  "limitations" => [
    "Keyword matches identify candidate script sections; they do not by themselves prove runtime behavior.",
    "Map event pages and common events are not decoded by this first pass.",
    "Recipe quantities, unlock conditions and effects require follow-up inspection of the identified code and event data."
  ]
}
File.write(File.join(output_dir, "RAPPORT_AUDIT_CRAFT_SOURCE_POKEMON_Z.json"), JSON.pretty_generate(payload) + "\n")
md = []
md << "# Audit des sources de craft — Pokémon Z v2.19.0"
md << ""
md << "- Scripts RXDATA analysés : #{entries.length}"
md << "- Scripts contenant des termes liés au craft : #{results.length}"
md << "- Entrées PBS items contenant des termes d'ingrédients/fabrication : #{ingredient_lines.length}"
md << "- Entrées de culture de baies : #{berry_count}"
md << "- Le fichier brut Scripts.rxdata n'est pas ajouté au dépôt."
md << "- Méthodes runtime de craft ciblées : #{craft_runtime_methods.keys.join(", ")}."
md << "- Constantes d'objets citées par le script : #{craft_item_catalog.length}."
md << "- Recettes structurées extraites : #{craft_recipes.length}."
md << "- Références à RECETAS_CRAFTEO dans tous les scripts : #{craft_progression_references.length}."
md << ""
md << "## Références à la progression des recettes"
craft_progression_references.each do |hit|
  md << "- #{hit["script_name"]} (ID #{hit["script_id"]}), ligne #{hit["line"]} — #{hit["code"]}"
end
md << ""
md << "## Scripts candidats"
results.each do |script|
  md << "### #{script["script_name"]} (ID #{script["script_id"]})"
  md << "- #{script["match_count"]} correspondance(s), #{script["source_line_count"]} lignes."
  script["matches"].first(80).each do |hit|
    md << "- Ligne #{hit["line"]} — #{hit["scope"] || "portée non identifiée"} — #{hit["keywords"].join(", ")}"
  end
  md << ""
end
md << "## Recettes structurées et noms PBS"
craft_recipes.each do |recipe|
  ingredients = recipe["ingredients"].map do |ingredient|
    "#{ingredient["quantity"]} x #{ingredient["display_name"] || ingredient["internal_name"]}"
  end
  md << "- Déblocage #{recipe["unlock_value"]} — **#{recipe["output_display_name"] || recipe["output_internal_name"]}** : #{ingredients.join(" + ")} (ligne #{recipe["source_line"]})."
end
md << ""

md << "## Code complet des méthodes du système de craft"
craft_runtime_methods.each do |method_name, method_data|
  md << "### #{method_name} (lignes #{method_data["start_line"]}–#{method_data["end_line"]})"
  md << "```ruby"
  md.concat(method_data["code"])
  md << "```"
  md << ""
end
md << "## Lignes structurelles liées aux recettes et matériaux"
craft_structural_lines.each do |hit|
  md << "- Ligne #{hit["line"]} — `#{hit["code"].gsub("`", "'")}`"
end
md << ""
md << "## Éléments runtime extraits"
craft_runtime_methods.each do |method_name, method_data|
  md << "### #{method_name} (ligne #{method_data["start_line"]})"
  method_data["code"].each_with_index do |code_line, offset|
    md << "- Ligne #{method_data["start_line"] + offset} — '#{code_line.strip.gsub("'", "’")}'"
  end
end
md << ""
md << "### Constantes d'objets associées"
craft_item_catalog.each do |item|
  md << "- #{item["internal_name"]} — #{item["display_name"] || "nom PBS non résolu"}"
end
md << ""
md << "## Limites"
payload["limitations"].each { |limitation| md << "- #{limitation}" }
File.write(File.join(output_dir, "RAPPORT_AUDIT_CRAFT_SOURCE_POKEMON_Z.md"), md.join("\n") + "\n")
puts "Audited #{entries.length} scripts; #{results.length} candidate craft-related scripts."
