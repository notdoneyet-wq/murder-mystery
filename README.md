# 🕵️ Mystery Detective: The Case Files

A detective-themed Murder Mystery game built with Streamlit where players investigate a crime, interrogate suspects, collect clues, uncover contradictions, and identify the hidden culprit.

The project began as a simple console-based game and was redesigned into an interactive web application with a modern user interface and replayable investigations.

---

## Overview

In each game, a new mystery is generated featuring:

- A unique victim
- Three suspects
- Individual motives and alibis
- Multiple clues
- Hidden contradictions
- A detective scoring system

Players must carefully analyze evidence, question suspects, and make a final accusation based on their investigation.

---

## Features

### 🎭 Dynamic Mystery Generation

Every new case generates:

- Random victim
- Random suspect names
- Random professions
- Random motives
- Random clues
- Random contradictions

This creates a different investigation each time the game is played.

---

### 🔎 Crime Scene Investigation

Players begin with a detailed crime scene report containing:

- Victim information
- Location details
- Initial evidence
- Investigation briefing

The crime scene serves as the foundation for the entire investigation.

---

### 👥 Suspect Investigation System

Each suspect includes:

- Name
- Profession
- Motive
- Alibi

Players can interrogate suspects and gather information before making a final accusation.

---

### 📋 Clue Collection System

Evidence discovered throughout the investigation is stored and displayed in a dedicated clue panel.

This allows players to:

- Track discovered clues
- Review evidence at any time
- Build a stronger case

---

### ⚠️ Contradiction Detection

Certain clues conflict with suspect alibis.

When contradictions are uncovered:

- Players gain detective points
- Additional investigation insights are revealed
- Suspect credibility decreases

This rewards careful analysis instead of random guessing.

---

### 🏆 Detective Score

The game includes a scoring system that rewards:

- Discovering contradictions
- Investigating suspects
- Solving the case correctly

Players are encouraged to gather evidence before making accusations.

---

### 🎨 Detective-Themed Streamlit Interface

The original terminal-based gameplay was redesigned into a modern web application featuring:

- Custom detective styling
- Interactive UI
- Sidebar controls
- Suspect cards
- Crime scene panels
- Evidence displays
- Investigation workflow

---

## Prompt Implementation Summary

### ✅ Prompt 1 — Console Murder Mystery

Implemented:

- 3 suspects
- Hidden culprit
- Interrogation system
- Accusation system
- Lists
- Dictionaries
- Functions
- Beginner-friendly structure

---

### ✅ Prompt 2 — Crime Scene & Clues

Implemented:

- Crime scene report
- Clue generation
- Clue storage
- Clue viewing system
- Investigation mechanics

---

### ✅ Prompt 3 — Enhanced Gameplay

Implemented:

- Random victim generation
- Detective scoring system
- Contradictions between evidence and alibis
- Points for contradiction discovery
- Replayable investigations

---

### ⚠️ Prompt 4 — Gemini AI Integration

#### Original Requirement

Generate dynamically using Gemini AI:

- Victim
- Suspects
- Alibis
- Clues
- Contradictions

#### Current Implementation

Instead of Gemini AI, the application uses procedural content generation powered by Python's built-in `random` module.

Content is generated from predefined data pools including:

- Names
- Professions
- Motives
- Clues
- Contradictions

#### Why This Approach Was Used

Advantages:

- No API key required
- No external service dependency
- No usage costs
- Faster startup
- Works offline
- Easier deployment
- Beginner-friendly codebase
- More reliable during demonstrations

#### Tradeoff

AI-generated mysteries can be more creative and varied.

However, procedural generation provides:

- Consistent gameplay
- Simpler architecture
- Better reliability
- Easier maintenance

For the scope of this project, procedural generation was chosen as a practical and accessible alternative.

---

### ✅ Prompt 5 — Streamlit Application

Implemented:

- Streamlit web application
- Detective-themed UI
- Sidebar
- Suspect cards
- Clue display panel
- Interactive investigation system

The project fully replaces the original console interface with a graphical web experience.

---

## Technologies Used

- Python
- Streamlit
- Random Module
- Session State Management
- Custom CSS

---

## Project Structure

```text
murder-mystery/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Running the Project

Install dependencies:

```bash
pip install streamlit
```

Run the application:

```bash
streamlit run main.py
```

Open the URL displayed in the terminal to begin investigating.

---

## Key Improvements Over the Original Version

### Before

- Console-based interface
- Text-only interaction
- Basic gameplay flow

### After

- Full Streamlit application
- Detective-themed design
- Sidebar controls
- Visual suspect cards
- Clue management panel
- Detective scoring
- Contradiction mechanics
- Randomized case generation
- Improved user experience

---

## Future Enhancements

Potential future upgrades include:

- Gemini AI generated mysteries
- Larger suspect pools
- Difficulty modes
- Save and load investigations
- Evidence board visualization
- Achievement system
- Multiple case types
- Sound effects and animations

---

## Conclusion

Mystery Detective transforms a simple console-based murder mystery into an interactive detective experience. Through investigation, clue analysis, contradiction detection, and strategic decision-making, players must solve the case and prove their detective skills.

Can you identify the culprit before the trail goes cold?
