# -*- coding: utf-8 -*-
# zones.json у робочій теці: {"61-3": ["531:4", 299, 235]} = id фону у Figma, верх панелі, ширина плашки (px аркуша 794×1123)
# Взірець — zones-passive-12-14.json поруч. Запускати з робочої теки, не звідси: maps/, gen/, out/ створяться там.
import json, os
Z={k:tuple(v) for k,v in json.load(open('zones.json',encoding='utf-8')).items()}
for _d in ('maps','gen','out'): os.makedirs(_d,exist_ok=True)
