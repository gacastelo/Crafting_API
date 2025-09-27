import json
from os.path import join
base_items = [
    {
        "item": "T4_BAG",
        "ingredients": [
            {"item": "T4_LEATHER", "quantity": 8},
            {"item": "T4_CLOTH", "quantity": 8}
        ]
    },
    {
        "item": "T4_MAIN_FROSTSTAFF",
        "ingredients": [
            {"item": "T4_PLANKS", "quantity": 16},
            {"item": "T4_METALBAR", "quantity": 8}
        ]
    },
    {
        "item": "T4_2H_FROSTSTAFF",
        "ingredients": [
            {"item": "T4_PLANKS", "quantity": 20},
            {"item": "T4_METALBAR", "quantity": 12}
        ]
    },
    {
        "item": "T4_2H_GLACIALSTAFF",
        "ingredients": [
            {"item": "T4_PLANKS", "quantity": 20},
            {"item": "T4_METALBAR", "quantity": 12}
        ]
    }
]

def generate_all_tiers(base, min_tier=4, max_tier=8):
    result = []

    for tier in range(min_tier, max_tier + 1):
        for base_recipe in base:
            # versão SEM @
            base_item = base_recipe["item"].replace("T4_", f"T{tier}_")
            base_ingredients = [
                {"item": ing["item"].replace("T4_", f"T{tier}_"), "quantity": ing["quantity"]}
                for ing in base_recipe["ingredients"]
            ]
            result.append({
                "item": base_item,
                "ingredients": base_ingredients
            })

            # versões COM @N
            for n in range(1, 5):
                new_item = f"{base_item}@{n}"
                new_ingredients = [
                    {
                        "item": ing["item"].replace("T4_", f"T{tier}_") + f"_LEVEL{n}@{n}",
                        "quantity": ing["quantity"]
                    }
                    for ing in base_recipe["ingredients"]
                ]
                result.append({
                    "item": new_item,
                    "ingredients": new_ingredients
                })
    return result

recipes = generate_all_tiers(base_items, 4, 8)

path = join('crafting.json')
with open(path, 'w', encoding="utf-8") as f:
    json.dump(recipes, f, indent=2, ensure_ascii=False)

