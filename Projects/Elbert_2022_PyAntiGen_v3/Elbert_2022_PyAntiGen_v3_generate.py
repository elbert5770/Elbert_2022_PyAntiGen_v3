"""
Example model builder. Outputs go to antimony_models/Example/ and generated/Example/.
"""
import os
import sys

import AntiGen_paths


from framework.pyantigen import PyAntiGen
from antimony_modules.Abeta.Abeta_production_clearance_elbert_1a import AbetaProductionModule
from antimony_modules.Abeta.APP_reactions_elbert_1a import APP_ReactionsModule
from antimony_modules.Tissue_Flows.cns_flows_elbert_1a import CNS_FlowsModule

def generate_antimony_model(Isotopes=['']):
    MODEL_NAME = AntiGen_paths.MODEL_NAME
    model = PyAntiGen(name=MODEL_NAME, isotopes=Isotopes)
    
    APP_ReactionsModule(model)
    
    Species_List = ['AB38','AB40','AB42']
    
    for Species in Species_List:
        AbetaProductionModule(model, Species=Species)
        CNS_FlowsModule(model, Species=Species)  

    print(f"Reactions generated: {model.counter}")
    print(f"Rules generated: {len(model.rules)}")

    model.generate(__file__, model_name=MODEL_NAME)
    
    print("\nModel generated successfully.")
    print("Next steps:")
    print(f"  1. Optionally edit parameters in antimony_models/{MODEL_NAME}/{MODEL_NAME}_parameters.csv")
    print(f"  2. From scripts/{MODEL_NAME}/, run: python {MODEL_NAME}_run.py")

if __name__ == "__main__":
    Isotopes = ['','13C6Leu']
    generate_antimony_model(Isotopes)
