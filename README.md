# AI Medicine Recommender (Part 1)

**A first version of a symptom-to-medicine recommender built with Prolog and Flask.** The user enters one symptom, and the Prolog knowledge base returns every medicine that treats it.

Programming paradigms course project.

➡ **See [Part 2](https://github.com/HebaDaher/-ai-searching-for-medicine-part2-)** for the extended version: several symptoms, ranking by match score, and a SQLite log.

> ⚠️ Educational project only. The results are **not medical advice**, and the prices, stores and "Buy now" links are simulated.

## How it works

- `med_knowledge.pl` holds facts such as `treats(paracetamol, [fever, headache]).` and the rule
  `recommend_medicine(Symptom, Medicine) :- treats(Medicine, Symptoms), member(Symptom, Symptoms).`
- `ai_medicine_bot.py` is a Flask app that turns the symptom into a safe Prolog atom ("sore throat" → `sore_throat`), queries the knowledge base with PySwip, and returns the matches as JSON.

## Run it

Requires [SWI-Prolog](https://www.swi-prolog.org/download/stable) (needed by PySwip) and Python 3.

```bash
pip install -r requirements.txt
python3 ai_medicine_bot.py
# open http://127.0.0.1:5050 and enter a symptom, e.g. fever or sore throat
```

## Project structure

```
ai_medicine_bot.py     Flask app + Prolog query
med_knowledge.pl       Prolog facts and rules
templates/index.html   page and front-end script
static/style.css       styles
```

## Links

- **Repository:** https://github.com/HebaDaher/ai-searching-for-medicine-
- **Part 2:** https://github.com/HebaDaher/-ai-searching-for-medicine-part2-
- **Author:** [Heba Daher](https://github.com/HebaDaher) · Computer Science, Canadian University Dubai

## More projects by Heba

- [VERA](https://github.com/HebaDaher/vera-study): graduation project: verifiable, human-confirmed AI-assisted research data analysis (study tool + prototypes)
- [Square POS Sales](https://github.com/HebaDaher/square-pos-showcase): multi-shop sales and expense platform on Square, with live sync, MFA, an audit trail and 200+ tests
- [Meal Planner & Ingredient Checker](https://github.com/HebaDaher/meal-planner): HCI project: allergen and sugar checking for real packaged food, with usability tracking
- [SheetSender](https://github.com/HebaDaher/sheetsender): hosted web app that sends consented customers email or WhatsApp messages from one Excel file per shop
- [AI Medicine Recommender](https://github.com/HebaDaher/-ai-searching-for-medicine-part2-): Prolog knowledge base + Flask: ranks medicines by how many symptoms they match
- [Independent Set](https://github.com/HebaDaher/independentset): NP-completeness proof and greedy vs brute-force visualizer
- [0/1 Knapsack Visualizer](https://github.com/HebaDaher/01knapsack): animated dynamic-programming table, traceback and greedy counterexample
- [HCI Study Tool](https://github.com/HebaDaher/hci-study): interactive lessons on business-function analysis and screen design
- [File Transfer Application](https://github.com/HebaDaher/file-transfer-application): TCP client/server for uploading, downloading and listing files
- [Configurable FSM in VHDL](https://github.com/raafehmd/BCS-307-Digital-Systems-Project) (team project, BCS 307 Digital Systems): ROM-driven finite-state-machine core with four controllers. I worked on the vending-machine controller and its testbench, the traffic-light testbench and the configuration ROM
- [StreamVault](https://github.com/HebaDaher/StreamVault) (team project, Database course, Spring 2026): streaming and analytics web app with Java Servlets/JSP, MySQL and MongoDB. Original repository by Sara Ammar
