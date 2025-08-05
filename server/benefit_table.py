import openai
import json
from sentence_transformers import SentenceTransformer, util

import json
import openai
# Load data from JSON files
with open("internal_data/public_scenario.json") as f1:
    public_data = json.load(f1)

with open("internal_data/WORKBOOK BENEFITSIMPACTS.json") as f2:
    workbook_data = json.load(f2)

categories = {
    "BENEFITS MAJORS": ["Benefits Major", "BENEFITS MAJORS"],
    "BENEFITS NEUTRAL": ["Benefits Neutral", "BENEFITS NEUTRAL"],
    "BENEFITS MINOR": ["Benefits Minor", "BENEFITS MINOR"],
    "NEUTRAL MAJOR": ["Neutral Major", "NEUTRAL MAJOR"],
    "NEUTRAL NEUTRAL": ["Neutral Neutral", "NEUTRAL NEUTRAL"],
    "NEUTRAL MINOR": ["Neutral Minor", "NEUTRAL MINOR"],
    "IMPACTS MAJORS": ["Impacts Major", "IMPACTS MAJORS"],
    "IMPACTS NEUTRAL": ["Impacts Neutral", "IMPACTS NEUTRAL"],
    "IMPACTS MINOR": ["Impacts Minor", "IMPACTS MINOR"]
}

def catg(data, cat, is_workbook=False):
    items = []
    if is_workbook:
        for scenario in data:
            for scenario_name, scenario_data in scenario.items():
                if cat in scenario_data and scenario_data[cat] is not None:
                    items.extend(scenario_data[cat])
    else:
        for scenario in data:
            if cat in scenario and scenario[cat] is not None:
                items.extend(scenario[cat].split('\\'))
    return [item.strip().lower() for item in items if item]

def mprompt1(publict, workt):
    # prompt = f"Find the most relevant match for the following statement:\n\n\"{publict}\"\n\nPossible matches:\n"
    prompt = ""
    for idx, text in enumerate(workt):
        prompt += f"Index: {idx}: {text.lower()}\n"
    # prompt += ""

    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": f"""You are an expert at matching similar items based on context.
            The user will give you an item, you need to match it to one of the items in this list: {prompt}.
            Reply with the following JSON format:
            {{
              "index": x (number, -1 if no match),
            }}
            """},
            {"role": "user", "content": publict}
        ],
        temperature=0,
        response_format={"type": "json_object"},
    )

    choice = json.loads(response.choices[0].message.content)['index']
    return int(choice)
    try:
        return int(choice) - 1
    except ValueError:
        return None

def mprompt2(publict, workt):
    # prompt = f"Find the most relevant match for the following statement:\n\n\"{publict}\"\n\nPossible matches:\n"
    prompt = ""
    for idx, text in enumerate(workt):
        prompt += f"Index: {idx}: {text.lower()}\n"
    # prompt += ""

    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": f"""You will receive a statement and a list of possible matches. Choose the item from the list that is the most similar in meaning to the given statement.

            - Focus only on semantic similarity.
            - Select the closest match from the list based on meaning.
            - If none of the items match, choose -1.

            List of items to match:
            {prompt}
            Reply with the following JSON format:
            {{
              "index": x (number, -1 if no match),
            }}
            """},
            {"role": "user", "content": publict}
        ],
        temperature=0.5,
        response_format={"type": "json_object"},
    )

    choice = json.loads(response.choices[0].message.content)['index']
    return int(choice)
    try:
        return int(choice) - 1
    except ValueError:
        return None

validation_data = {
    "BENEFITS MAJORS": [
        ("1: agriculture -> almonds and pistachios in southern california +sj valley",
         "sj valley & southern ca agriculture"),
        ("2: east side waterways enhanced through the delta cross-channel (walnut grove) via sacramento river water. -> diversions through east delta to get to ca aqueduct. -> folks who are there get fresh water",
         "freshwater diversions to east waterways"),
        ("5: benefit: more support because making everyone happy? more funding streams?",
         "increased funding?fiscal support (x2)"),
        ("1: water temps",
         "water temperature"),
        ("2: more storage and more use w/reservoir",
         "added storage/reserves (x2)"),
        ("3: flexibility in dam operations (localized + downstream) -> self-reliance for humans (farmers) rather than relying on the gov’t.",
         "flexibility (x2)"),
        ("3: recreation, fiscal related to recreation, $ for region",
         "increased recreation (x2)"),
        ("4: overall enhancement of delta region, beauty, aesthetics (beaches, riparian levees) habitat",
         "region enhancement (x2)"),
        ("1: forces water rights conversations",
         "potential water rights changes"),
        ("2: technological solutions- open door for more innovation",
         "technological solutions"),
        ("1: central valley farmers -> barbara says just san joaquin valley",
         "sj & central valley farmers"),
        ("2: la",
         "los angeles"),
        ("3: says they are going to help w/flood but probably not, maybe worse",
         "No valid match found"),
        ("1: job creation, maintaining restored land",
         "job creation"),
        ("1: construction",
         "engineers / construction"),
        ("2: state and federal water contractors",
         "state & federal water contractors (x2)"),
        ("1: giant portion of state relies upon water",
         "state & federal water contractors (x2)"),
        ("1: repatriation of land back to communities",
         "land use changes (preservation)"),
        ("2: nature access (recreation not a key word)",
         "nature access"),
        ("1: scenarios w",
         "No valid match found"),
        ("tek as part of modeling",
         "technological solutions"),
    ],

    "BENEFITS NEUTRAL": [
        ("1: smaller farms and municipalities",
         "small farms & municipalities"),
        ("1: pollution removal of boat",
         "boat pollution removal"),
        ("2: mitigate high run-off from san joaquin river",
         "mitigate san joaquin river run off"),
        ("1: recycled water sewer systems feedlots and every community",
         "recycled water sewer systems"),
        ("2: less water in the delta for fishes + wildlife",
         "reduced delta water for fish and wildlife"),
        ("1: doesn’t cost much & gov’t has limited resources to allocate",
         "low investment + limited resource allocation"),
        ("1: no need for tcups- cost savings here",
         "no tcups- cost savings"),
        ("1: protect delta legacy communities & vulnerable (esp. sj river) communities",
         "protects delta vulnerable communities (x3)"),
        ("1: low lying areas communities",
         "low lying communities"),
        ("1: small communities",
         "small farms & municipalities"),
        ("2: short term benefits salinity",
         "short term benefit reduced salinity"),
        ("3: construction benefits",
         "construction"),
        ("2: sop carbon release",
         "reduced carbon (x2)"),
        ("1: protects delta cities protects tunnel intake, (north delta) preserves & protects",
         "protects delta vulnerable communities (x3)"),

    ],

    "BENEFITS MINOR": [
        ("1: s. of delta exporters",
         "south of delta exporters"),
        ("1: run-off from san joaquin",
         "san joaquin river run off"),
        ("2: trash removal, cleaning the pollution from h2o",
         "water pollution removal"),
        ("1: drought barrier can be effective in near term. allows freshwater to be prioritized for other uses",
         "drought barriers (short term)"),
        ("1: operations (unmet standards)",
         "unmet standards"),
        ("1: $$$ costly",
         "costs"),
        ("2: short term benefits",
         "short term benefits"),
        ("1: political (illegible)",
         "No valid match found"),
        ("1: land and water should be restored to tribes",
         "tribal repatriation of land & water"),
    ],

    "NEUTRAL MAJOR": [
        ("1: case-by-case wetland restoration benefits -> can restore each wetland as needed on a case by case basis",
        "case-by-case wetland restoration"),
        ("1: water quality?",
         "water quality"),
        ("1: eventual loss of conveyance due to sea level",
         "loss of conveyance due to slr"),
        ("1: major: intrusion of salinity will continue to move par of sea increase. what is considered normal no longer exists. what’s next normal definition?",
         "salinity intrusion w slr"),
        ("1: the benefits of this scenario are intersectional, not independent. model them as (illegible)",
         "intersectional benefits"),
        ("1: impacts to fisheries",
         "fish & fisheries"),
    ],

    "NEUTRAL NEUTRAL": [
        ("1: worried about spraying of pesticides that kill wildlife to control sav.",
         "sav pesticides kill wildlife"),
        ("1: cold water pool for spawning salmon",
         "cold water pools for salmon spawning"),
        ("2: reduced exports",
         "reduced exports"),
        ("3: water recycling",
        "water recycling"),
        ("4: mandatory conservation",
         "mandatory conservation"),
        ("1: need for more, new regulations to manage and keep track",
         "new reguation requirements"),
        ("1: tunnel a subset of bolster and fortified?",
         "subset of bolster & fortify?"),
        ("1: is this scale of engineering effective? can it solve salinity?",
         "is large scale engineering effective?"),
    ],

    "NEUTRAL MINOR": [
        ("1: political, existing power structure",
         "political power structures"),
        ("1: maintain levees while we transition",
         "transitional levee maintenance"),
    ],

    "IMPACTS MAJORS": [
        ("1: barriers as a major issue in recreation & hydrodynamics of the delta -> algae buildups -> enormous & immediate -> direct impacts to local businesses",
         "tourism & local business (x2)"),
        ("2: submerged aquatic veg -> restorations are meant to restore ecological function but can’t because of veg. (wq, flow, nutrients).",
         "ecosystem & habitat (x2)"),
        ("1: (illegible) recreation needs and demands",
         "recreation demand"),
        ("2: “targeted” restoration is a value judgment. restored for what? for who? -> folks want: eco machine restoration in the central delta -> f.t., webb, bethel, jersey, bradford, bacon, etc.",
         "politicizing (restore for what/who?)"),
        ("2: political component to dam management",
         "politics of reservoir (mis)management (x3)"),
        ("3: lack of direct understanding from the gov’t on management needs.",
         "politicizing (restore for what/who?)"),
        ("4: soring run salmon dying b/c of high water temps -> dams w/high water temps.",
         "high water temperature"),
        ("5: negative impact- local loss of habitat + control",
         "ecosystem & habitat (x2)"),
        ("1: new housing",
         "new housing"),
        ("2: exponential growth -> hotter, drier, windier, no fog, raised water temp. less water",
         "exponential climate change"),
        ("3: habs",
         "habs (x2)"),
        ("4: invasive weeds (neg. impact on water quality too + recreation)",
         "savs / non-native species - vegetation (x2)"),
        ("1: cost",
         "costs"),
        ("3: impacts on ecosystems, recreation",
         "recreation"),
        ("4: dam safety risks",
         "safety risks"),
        ("4: delta frontline residents",
         "delta residents (x2)"),
        ("5: tribal cultural activities",
         "tribal/cultural"),
        ("6: agriculture",
         "agriculture (x2)"),
        ("7: recreational users",
         "recreation (x2)"),
        ("8: tourism",
         "tourism & local business (x2)"),
        ("9: fishing",
         "fishing & fisheries (x2)"),
        ("1: agricultural costs",
         "costs"),
        ("1: potential for debris & silt to all go to the tunnel input",
         "silt & debris"),
        ("2: fisheries",
         "fishing & fisheries (x2)"),
        ("3: tribal/cultural fishing first then sustenance",
         "tribal/cultural"),
        ("4: agricultural",
         "agriculture (x2)"),
        ("2: delta agriculture",
         "in-delta agriculture"),
        ("3: municipal water users (stockton)",
         "municipal water users"),
        ("4: harmful algae bloom, reduced water quality",
         "reduced water quality"),
        ("6: fish and wildlife",
         "fish & wildlife"),
        ("1: ag interests (in delta) (hard)",
         "agriculture (x2)"),
        ("2: ag upstream",
         "up stream agriculture"),
        ("3: yolo bypass",
         "yolo pybpass"),
        ("1: boating (invasive)",
         "boating"),
        ("2: agriculture",
         "agriculture (x2)"),
        ("3: large impacts fish and wildlife",
         "fish & wildlife"),
        ("1: potamocorbula could move upstream further decimating food web (hamoch et al.)",
         "wildlife / food web (x2)"),
        ("7: recreation",
         "recreation"),
        ("1: does this scenario include burning (tek) for soil & wq health?",
         "tek burning for soil & wq health"),
    ],

    "IMPACTS NEUTRAL": [
        ("1: gates can reverse flows",
         "gates can reverse flow"),
        ("2: nonnative species -> vegetation -> mike: if we blasted big break with salt water for mitigation of sav the system may benefit",
         "non-native species - vegetation"),
        ("1: will increase aquifer recharge -> evaporation of water",
         "water evaporation"),
        ("1: heat & stagnant water -> mosquitoes, diseases -> habs",
         "stagnant water - habs - disease"),
        ("2: political hot potato",
         "politicizing"),
        ("1: lots of definition issues: when will drought barriers and tucps be triggered?",
         "clarify barrier/tucp operations"),
        ("1: so cal communities + wildlife/habitats are impacted by storage + reliance in so cal",
         "storage reliance in southern ca"),
        ("1: drought unclear!",
         "drought management unclear"),
        ("1: invasive species",
         "invasive species"),
        ("1: stockton & suisun city epicenter of levee vulnerability",
         "levee vulnerability (stockton/ suisun city)"),
        ("1: add dredging?",
         "dredging"),
        ("2: subsidence?",
         "subsidence (?)"),
    ],
    "IMPACTS MINOR": [
        ("1: people & ag",
         "agriculture"),
        ("1: coordination w. upstream h20 (dam) providers",
         "upstream coordination w/ water resevoirs"),
        ("$?",
         "unknown costs"),
    ]
}

model = SentenceTransformer('all-MiniLM-L6-v2')

def cosine_similarity(text1, text2):
    embedding1 = model.encode(text1, convert_to_tensor=True)
    embedding2 = model.encode(text2, convert_to_tensor=True)
    return util.cos_sim(embedding1, embedding2).item()

mr1 = {}
mr2 = {}

for cat, (public_cat, workbook_cat) in categories.items():
    public_items = catg(public_data, public_cat)
    workbook_items = catg(workbook_data, workbook_cat, is_workbook=True)

    mappings1 = []
    mappings2 = []
    for pub_item in public_items:
        best_match1 = mprompt1(pub_item, workbook_items)
        best_match2 = mprompt2(pub_item, workbook_items)

        if best_match1 is not None and 0 <= best_match1 < len(workbook_items):
            mappings1.append((pub_item, workbook_items[best_match1]))
        else:
            mappings1.append((pub_item, "No valid match found"))

        if best_match2 is not None and 0 <= best_match2 < len(workbook_items):
            mappings2.append((pub_item, workbook_items[best_match2]))
        else:
            mappings2.append((pub_item, "No valid match found"))

    mr1[cat] = mappings1
    mr2[cat] = mappings2

for cat, mappings in mr1.items():
    print(f"\nCategory: {cat}")
    for public_text, workbook_text in mappings:
        print(f"Public: {public_text}")
        print(f"Workbook: {workbook_text}")

for cat, mappings in mr2.items():
    print(f"\nCategory: {cat}")
    for public_text, workbook_text in mappings:
        print(f"Public: {public_text}")
        print(f"Workbook: {workbook_text}")

def accuracy_string_matching(mappings, validation_pairs):
    correct_matches = 0
    total_matches = 0
    for (public_text, workb_text) in mappings:
        for (val_public, val_workbook) in validation_pairs:
            if public_text == val_public:
                if workb_text.lower() == val_workbook.lower():
                    correct_matches += 1
                total_matches += 1
                break  # Stop checking further once matched with a validation pair
    return (correct_matches / total_matches) * 100 if total_matches > 0 else 0


accuracy1 = 0
accuracy2 = 0
total_categories = len(validation_data)

for cat, val_pairs in validation_data.items():
    accuracy1 += accuracy_string_matching(mr1.get(cat, []), val_pairs)
    accuracy2 += accuracy_string_matching(mr2.get(cat, []), val_pairs)

accuracy1 /= total_categories
accuracy2 /= total_categories

print(f"\n mprompt1 (String Matching): {accuracy1:.2f}%")
print(f"mprompt2 (String Matching): {accuracy2:.2f}%")

import json
def save_json(data, filename):
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

import re
workbook_mappings = json.load(open("data/workbook_mappings.json"))
for title, mappings in workbook_mappings.items():
    for i, mapping in enumerate(mappings):
        [public, internal] = mapping
        cleaned_public = re.sub(r"^\d+:\s*", "", public)
        mappings[i] = [cleaned_public, internal]
save_json(workbook_mappings, "data/workbook_mappings.json")

workbook_internal = json.load(open("internal_data/WORKBOOK BENEFITSIMPACTS.json"))
note_mapping = {}
for scenario in workbook_internal:
    for scenario_name, scenario_data in scenario.items():
        for cat, notes in scenario_data.items():
            if cat == "SUMMARY": 
                continue
            if notes is None:
                continue
            for note in notes:
                note_mapping[note.lower()] = scenario_name
save_json(note_mapping, "data/note_mapping.json")

workbook_mappings = json.load(open("data/workbook_mappings.json"))
for cat, mappings in workbook_mappings.items():
    for i, mapping in enumerate(mappings):
        [public, internal] = mapping
        scenario_name = note_mapping.get(internal.lower(), None)
        mappings[i] = [public, internal, scenario_name]
    workbook_mappings[cat] = mappings
save_json(workbook_mappings, "data/workbook_mappings-2.json")


