# Health@Home (2022)

Built during the COVID-19 pandemic, Health@Home recommends an over-the-counter medication for common symptoms so you don't have to make a trip to the doctor or pharmacy just to find out what to take.

> **Disclaimer:** This was a hackathon project. Its suggestions are not medical advice.

## How it works

1. Enter your age and weight on the **Questionnaire** page.
2. Pick a symptom: temperature, pain, constipation, diarrhea, fatigue, muscle aches, cough, headache, nausea, or acid reflux.
3. Some symptoms ask a follow-up question, such as a pain level from 1 to 10.
4. The page shows matching medications (Tylenol, Advil, Aleve, Miralax, Imodium, Mucinex, and others) with an age- or weight-based dose taken from standard package dosing tables. For severe symptoms it tells you to see a doctor.

All logic runs in the browser. Nothing is sent to a server or stored.

## Files

- `index.html`: landing page with a background video
- `questionnaire.html`: the symptom form and dosing logic
- `aboutus.html`: project mission and explanation

## Running

Open `index.html` in a browser. No build step or server is needed.
