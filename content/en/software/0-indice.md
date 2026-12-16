+++
# Atlas software index (AOP Lab redesign); rows come from data/software.yaml.
widget = "aop_software_index"
headless = true
active = true
weight = 1
title = ""
filter_label = "Filter by theme"
count_label = "packages"

[[filters]]
  label = "All"
[[filters]]
  label = "Accessibility and routing"
  types = ["access"]
[[filters]]
  label = "Public transport (GTFS)"
  types = ["gtfs"]
[[filters]]
  label = "Brazilian data"
  types = ["brdata"]
[[filters]]
  label = "Spatial tools"
  types = ["spatial"]
+++
