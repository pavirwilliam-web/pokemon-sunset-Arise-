require "json"
require "fileutils"
DATA_DIR = "assets/pokemon-z/source-data/Data"
REPORT_DIR = "bibliotheque/09_DONNEES_ET_MECANIQUES/catalogues-pokemon-z"
module RPG
  class MapInfo; end
  class Map; end
  class Event; end
  class Event::Page; end
  class Event::Page::Condition; end
  class Event::Page::Graphic; end
  class EventCommand; end
  class CommonEvent; end
  class Troop; end
  class Troop::Page; end
  class Troop::Page::Condition; end
  class MoveCommand; end
  class MoveRoute; end
  class AudioFile; end
  class BGM; end
  class BGS; end
  class SE; end
  class Table; end
end

# RGSS primitive classes referenced by Marshal data. They are inert audit stubs:
# event extraction only reads map/event/page/command fields.
class Tone
  def self._load(data)
    value = allocate
    value.instance_variable_set(:@marshal_data, data)
    value
  end
end
class Color
  def self._load(data)
    value = allocate
    value.instance_variable_set(:@marshal_data, data)
    value
  end
end
class Table
  def self._load(data)
    table = allocate
    table.instance_variable_set(:@marshal_data, data)
    table
  end
end
FileUtils.mkdir_p(REPORT_DIR)
CRAFT_TERMS = /RECETAS_CRAFTEO|pbItemCrafter|pbCraftItem|canCraft\?|craft|crafte|receta|fabric|ingredien|material|Pok[eé]toxina|Guijarro|Pelaje|Madera|Pluma|Polvo|Brasa|Roc[ií]o|Ectoplasma|Escama|Embri[oó]n|Baya/i
SCRIPT_TERMS = /RECETAS_CRAFTEO|pbItemCrafter|pbCraftItem|canCraft\?|pbReceiveItem|pbStoreItem|pbHasItem|pbQuantity|pbDeleteItem/i
def ivar(object, name)
  object.instance_variable_get("@#{name}") if object.respond_to?(:instance_variable_get)
rescue StandardError
  nil
end
def collect_strings(value, output, depth = 0)
  return if depth > 8
  case value
  when String then output << value.dup.force_encoding("UTF-8").scrub
  when Array then value.each { |item| collect_strings(item, output, depth + 1) }
  when Hash
    value.each { |key, item| collect_strings(key, output, depth + 1); collect_strings(item, output, depth + 1) }
  end
end
def safe_value(value, depth = 0)
  return "[depth-limit]" if depth > 12
  case value
  when NilClass, TrueClass, FalseClass, Numeric then value
  when String then value.dup.force_encoding("UTF-8").scrub
  when Symbol then value.to_s
  when Array then value.map { |item| safe_value(item, depth + 1) }
  when Hash
    value.each_with_object({}) { |(key, item), out| out[safe_value(key, depth + 1).to_s] = safe_value(item, depth + 1) }
  else
    {"_class" => value.class.name.to_s}
  end
end
def instance_data(object)
  return {} unless object && object.respond_to?(:instance_variables)
  object.instance_variables.each_with_object({}) do |name, out|
    out[name.to_s.delete_prefix("@")] = safe_value(object.instance_variable_get(name))
  end
rescue StandardError
  {}
end
def command_records(list, context, records, related_pages, progression_commands, progression_pages)
  return unless list.is_a?(Array)
  page_commands = []
  matched = []
  has_progression = false
  list.each_with_index do |command, index|
    code = ivar(command, "code")
    next unless code
    strings = []
    collect_strings(ivar(command, "parameters"), strings)
    joined = strings.join(" | ")
    params = safe_value(ivar(command, "parameters"))
    entry = {"command_index" => index, "command_code" => code, "text" => joined[0, 3000], "parameters" => params}
    page_commands << entry
    variable_926 = (code == 122 && params.is_a?(Array) && params[0].is_a?(Numeric) && params[1].is_a?(Numeric) && params[0] <= 926 && params[1] >= 926) ||
      (code == 111 && params.is_a?(Array) && params[0] == 1 && params[1] == 926) ||
      joined.match?(/\\$game_variables\\[926\\]|\\bv\\[926\\]/i)
    if variable_926
      progression_commands << context.merge(entry)
      has_progression = true
    end
    if joined.match?(CRAFT_TERMS)
      matched << context.merge(entry.merge("script_related" => joined.match?(SCRIPT_TERMS)))
    end
  end
  records.concat(matched)
  unless matched.empty?
    related_pages << context.merge("commands" => page_commands)
  end
  if has_progression
    progression_pages << context.merge("commands" => page_commands)
  end
end
records = []
related_pages = []
progression_commands = []
progression_pages = []
parse_errors = []
map_files = Dir.glob(File.join(DATA_DIR, "Map*.rxdata")).sort
map_files.each do |path|
  map_id = File.basename(path)[/Map(\d+)\.rxdata/i, 1].to_i
  begin
    map = Marshal.load(File.binread(path))
    events = ivar(map, "events")
    next unless events.is_a?(Hash)
    events.each do |event_id, event|
      pages = ivar(event, "pages")
      next unless pages.is_a?(Array)
      pages.each_with_index do |page, page_index|
        condition = instance_data(ivar(page, "condition"))
        context = {"source_type" => "map_event", "source_file" => File.basename(path),
          "map_id" => map_id, "event_id" => event_id, "event_name" => ivar(event, "name").to_s,
          "page_index" => page_index + 1, "page_condition" => condition}
        command_records(ivar(page, "list"), context, records, related_pages, progression_commands, progression_pages)
      end
    end
  rescue StandardError => e
    parse_errors << {"file" => File.basename(path), "error" => "#{e.class}: #{e.message}"}
  end
end
common_path = File.join(DATA_DIR, "CommonEvents.rxdata")
common_count = 0
if File.file?(common_path)
  begin
    common_events = Marshal.load(File.binread(common_path))
    if common_events.is_a?(Array)
      common_count = common_events.length
      common_events.each do |event|
        next unless event
        context = {"source_type" => "common_event", "source_file" => "CommonEvents.rxdata",
          "common_event_id" => ivar(event, "id"), "event_name" => ivar(event, "name").to_s}
        command_records(ivar(event, "list"), context, records, related_pages, progression_commands, progression_pages)
      end
    end
  rescue StandardError => e
    parse_errors << {"file" => "CommonEvents.rxdata", "error" => "#{e.class}: #{e.message}"}
  end
end
records.sort_by! { |r| [r["source_type"], r["map_id"].to_i, r["event_id"].to_i, r["page_index"].to_i, r["command_index"].to_i] }
script_records = records.select { |r| r["script_related"] }
payload = {"source" => "Existing Pokémon Z v2.19.0 RPG Maker event data in repository",
  "map_files_found" => map_files.length, "common_events_found" => File.file?(common_path),
  "common_event_count" => common_count, "matching_event_commands" => records.length,
  "script_related_commands" => script_records.length, "records" => records,
  "craft_related_pages" => related_pages, "recipe_progression_commands" => progression_commands, "recipe_progression_pages" => progression_pages,
  "parse_errors" => parse_errors,
  "limitations" => ["Static extraction only; game events are not executed.", "Every event page that changes or checks variable 926 is exported in full as recipe_progression_pages.", "Event command parameters and page conditions are serialized in a JSON-safe form to expose variable, switch, and conditional operands.",
    "Unlock conditions may depend on variables, switches, quests, or scripts outside matched event text.",
    "Item effects require tracing runtime handlers and PBS data separately."]}
json_path = File.join(REPORT_DIR, "RAPPORT_AUDIT_CRAFT_EVENTS_POKEMON_Z.json")
md_path = File.join(REPORT_DIR, "RAPPORT_AUDIT_CRAFT_EVENTS_POKEMON_Z.md")
File.write(json_path, JSON.pretty_generate(payload) + "\n")
md = ["# Audit des événements de Craft — Pokémon Z v2.19.0", "",
  "- Fichiers de cartes trouvés : #{map_files.length}",
  "- Événements communs : #{common_count}",
  "- Commandes d'événement correspondant aux termes Craft : #{records.length}",
  "- Commandes liées aux appels/scripts de Craft : #{script_records.length}",
  "- Erreurs de désérialisation : #{parse_errors.length}", "", "## Occurrences relevées"]
records.each do |record|
  location = if record["source_type"] == "map_event"
    "Carte #{record["map_id"]}, événement #{record["event_id"]} (#{record["event_name"]}), page #{record["page_index"]}"
  else
    "Événement commun #{record["common_event_id"]} (#{record["event_name"]})"
  end
  md << "- **#{location}**, commande #{record["command_index"]} / code #{record["command_code"]} : #{record["text"]}"
end
md << ""
md << "## Erreurs de désérialisation"
parse_errors.each { |error| md << "- #{error["file"]} : #{error["error"]}" }
md << ""
md << "## Limites"
payload["limitations"].each { |limitation| md << "- #{limitation}" }
File.write(md_path, md.join("\n") + "\n")
puts "Scanned #{map_files.length} maps and #{common_count} common events; found #{records.length} craft-related commands across #{related_pages.length} related pages; #{parse_errors.length} parse errors."
