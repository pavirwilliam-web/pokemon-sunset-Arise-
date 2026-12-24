#!/usr/bin/env ruby
require "json"
require "set"

def plain(value, seen = Set.new, depth = 0)
  raise "Marshal nesting exceeds 80 levels" if depth > 80
  return "[DEPTH_LIMIT]" if depth > 80
  case value
  when NilClass, TrueClass, FalseClass, Numeric
    value
  when String
    value.encode("UTF-8", invalid: :replace, undef: :replace, replace: "�")
  when Symbol
    value.to_s
  when Array
    oid = value.object_id
    return "[CYCLE]" if seen.include?(oid)
    seen.add(oid)
    out = value.map { |v| plain(v, seen, depth + 1) }
    seen.delete(oid)
    out
  when Hash
    oid = value.object_id
    return "[CYCLE]" if seen.include?(oid)
    seen.add(oid)
    out = {}
    value.each { |k, v| out[plain(k, seen, depth + 1).to_s] = plain(v, seen, depth + 1) }
    seen.delete(oid)
    out
  else
    oid = value.object_id
    return "[CYCLE]" if seen.include?(oid)
    seen.add(oid)
    attrs = {}
    value.instance_variables.each do |ivar|
      attrs[ivar.to_s.delete_prefix("@")] = plain(value.instance_variable_get(ivar), seen, depth + 1)
    end
    seen.delete(oid)
    {"__class__" => value.class.name, "__attributes__" => attrs}
  end
end

def define_missing_class(name)
  module_only = name.end_with?("::")
  parts = name.split("::").reject(&:empty?)
  raise "Cannot define empty missing constant" if parts.empty?
  parent = Object
  parts[0...-1].each do |part|
    unless parent.const_defined?(part, false)
      parent.const_set(part, Module.new)
    end
    parent = parent.const_get(part, false)
    raise "Expected module while defining #{name}" unless parent.is_a?(Module)
  end
  leaf = parts[-1]
  unless parent.const_defined?(leaf, false)
    parent.const_set(leaf, module_only ? Module.new : Class.new)
  end
end

def load_with_missing_data_classes(raw)
  attempts = 0
  begin
    Marshal.load(raw)
  rescue ArgumentError => e
    match = e.message.match(/undefined class\/module ([A-Za-z0-9_:]+)/)
    raise unless match && attempts < 40
    define_missing_class(match[1])
    attempts += 1
    retry
  end
end

ARGV.each do |path|
  begin
    raw = File.binread(path)
    object = load_with_missing_data_classes(raw)
    output = File.basename(path) + ".json"
    File.write(output, JSON.pretty_generate({"source" => path, "bytes" => raw.bytesize, "root_class" => object.class.name, "data" => plain(object)}) + "\n")
    puts "#{path}: decoded #{object.class} (#{raw.bytesize} bytes) -> #{output}"
  rescue => e
    warn "#{path}: decode failed: #{e.class}: #{e.message}"
    exit 2
  end
end
