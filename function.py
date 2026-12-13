import json
import os
import re

def to_cm(value: str) -> float | None:
    match = re.match(r'\s*([\d.]+)\s*(cm|meters)', value)
    if not match:
        return None
    number, unit = float(match.group(1)), match.group(2)
    return number * 100 if unit == 'meters' else number

def find_tallest(gender: str, has_work: bool) -> dict | None :
    base_dir = os.path.dirname(os.path.abspath(__file__))
    json_file_path = os.path.join(base_dir, 'api', 'all.json')

    with open(json_file_path, 'r', encoding='utf-8') as f:
        heroes = json.load(f)

    max_height = None
    tallest_hero = None

    for hero in heroes:
        hero_gender = hero['appearance']['gender']
        hero_occupation = hero['work']['occupation']


        if hero_gender.lower() == gender.lower() and (hero_occupation != '-') == has_work:
            hero_height = to_cm(hero['appearance']['height'][1])

            if hero_height is not None and (max_height is None or hero_height > max_height):
                max_height = hero_height
                tallest_hero = hero

    return tallest_hero

