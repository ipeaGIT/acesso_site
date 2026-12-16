+++
# Atlas software index (AOP Lab redesign); rows come from data/software.yaml.
widget = "aop_software_index"
headless = true
active = true
weight = 1
title = ""
filter_label = "Filtrar por tema"
count_label = "pacotes"

[[filters]]
  label = "Todos"
[[filters]]
  label = "Acessibilidade e roteamento"
  types = ["access"]
[[filters]]
  label = "Transporte público (GTFS)"
  types = ["gtfs"]
[[filters]]
  label = "Dados do Brasil"
  types = ["brdata"]
[[filters]]
  label = "Ferramentas espaciais"
  types = ["spatial"]
+++
