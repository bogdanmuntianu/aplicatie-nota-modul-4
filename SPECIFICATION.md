# Gravity Platformer - Specification

## Overview
Creează un joc platformer 2D în care jucătorul poate schimba direcția gravitației pentru a merge pe podea, pereți și tavan. Jocul trebuie să fie bazat pe generare procedurală de niveluri, dar fiecare nivel trebuie să fie garantat posibil.

---

## Mecanica Principală

### Core Mechanics
- **Mișcare stânga/dreapta** - Controlul orizontal al personajului
- **Săritură în direcția opusă gravitației** - Săritul se execută în direcția opusă direcției de cădere
- **Schimbarea gravitației în 4 direcții** - Sus, Jos, Stânga, Dreapta
- **Rotația vizuală a personajului** - Personajul se rotează în funcție de direcția gravitației
- **Timer de speedrun pentru fiecare nivel** - Cronometru pentru fiecare nivel
- **Obstacole cu reset** - Obstacole care trimit jucătorul la începutul nivelului și resetează timpul

---

## Procedural Level Generation

### Algoritm de Generare
Generatorul trebuie să funcționeze în doi pași:

1. **Generarea unui traseu garantat de la start la finish**
   - Creează o cale sigură și parcurgibilă din punctul de start la punctul final
   - Îi asigură fezabilitatea pe toate platformele

2. **Adăugarea de obstacole și elemente de gameplay**
   - Plasează obstacole în jurul traseului
   - Adaugă elemente decorative și mecanice
   - Plasează checkpoint-uri

### Dificultate Progresivă
Nivelurile trebuie să devină progresiv mai dificile:
- Nivel 1-3: Platforme simple, gravitație pe o axă
- Nivel 4-6: Platforme mobile, pereți cu gravitație
- Nivel 7+: Combinații complexe, schimbări frecvente de gravitație

---

## Biome-uri Procedurale

### Tipuri de Biome
- **Low Gravity Zone** - Gravitație slabă, sărituri mai ample
- **High Speed Zone** - Platforme care se mișcă rapid
- **Reverse Controls Zone** - Controalele sunt inversate
- **Zero Friction Zone** - Platforme alunecătoare, fără fricțiune

Fiecare biome are propriile caracteristici vizuale și mecanice.

---

## Sistem de Abilități Unlockable

### Abilități Disponibile
- **Dash în direcția gravitației** - Mișcare rapidă în direcția curentă de cădere
- **Double jump** - Posibilitatea de a sări de două ori
- **Slow motion temporar** - Încetinirea timpului pentru un interval
- **Teleport scurt** - Teleportare pe o distanță limitată

### Deblochare Progresivă
Abilitățile se deblochează pe măsură ce:
- Crește dificultatea generatorului
- Jucătorul avansează prin niveluri
- Se ating anumite milestone-uri

---

## Replay System

### Funcționalități
- **Salvarea input-urilor jucătorului** - Stocarea tuturor inputurilor/comenzilor
- **Replay run** - Redarea unei rulări complete a nivelului
- **Ghost player pentru speedrun** - Afișarea unui jucător fantomă care urmărește cea mai bună run

---

## Editor de Nivel

### Funcționalități
- **Editor simplu pentru creare de niveluri custom**
  - Plasare de platforme
  - Plasare de obstacole
  - Setare punct start și finish

- **Salvare și export seed-uri**
  - Salvare niveluri în format custom
  - Export seed-uri pentru reproducere

- **Testare niveluri create**
  - Testare directă din editor
  - Verificare fezabilitate

---

## Sisteme Dinamice

### Gravitația Afectează Nivelul
- **Platforme mobile** - Se mișcă atunci când gravitația se schimbă
- **Uși** - Se deschid/închid în funcție de direcția gravitației
- **Spike-uri** - Se retrag atunci când gravitația se schimbă

---

## Checkpoint System

### Mecanica Checkpoint-urilor
- **Plasare procedurală/manuală** - Checkpoint-uri distribuite strategic
- **Respawn la ultimul checkpoint** - Jucătorul reapare la ultimul checkpoint vizitat
- **Resetul timer-ului** - Opțional la checkpoint

---

## Polish Vizual

### Efecte Vizuale
- **Screen shake mic la impact** - Vibrație ușoară în caz de coliziune
- **Animație smooth la rotirea playerului** - Rotație fluidă a personajului
- **Trail când jucătorul cade** - Traseu vizual care urmărește căderea
- **Background gradient animat** - Fundal cu gradient care se animate
- **Particule la schimbarea gravitației** - Efecte de particule la fiecare schimbare
- **Particule la aterizare** - Efecte la aterizare
- **Sunet la schimbarea gravitației** - Efecte sonore pentru schimbări

---

## Sisteme Importante

### Core Systems
1. **Procedural Generation garantat posibil**
   - Algoritm care asigură fezabilitate
   - Validare după generare

2. **2-3 Biome-uri procedurale**
   - Cu caracteristici unice
   - Progresie logică

3. **Seed System pentru reproducerea nivelurilor**
   - Salvare și încărcare seed-uri
   - Reproducere identică pe același seed

4. **Score + Timer System**
   - Tracking score (colecție obiecte/time)
   - Leaderboard local
   - PB (Personal Best) tracking

---

## Obiectiv Final

Proiectul trebuie să demonstreze:
- ✅ Procedural generation - Level generation algoritm
- ✅ Mecanici de fizică personalizată - Gravity system
- ✅ Replay system - Input recording & playback
- ✅ Tool development - Level editor
- ✅ Polish vizual - Efecte și animații

---

## Arhitectura Recomandata

```
game/
├── core/
│   ├── physics.py          # Physics engine
│   ├── gravity.py          # Gravity system
│   └── entities.py         # Player, platforms, obstacles
├── generation/
│   ├── procedural.py       # Procedural generation
│   ├── level_generator.py  # Level builder
│   └── validation.py       # Validatează fezabilitate
├── systems/
│   ├── replay.py           # Replay system
│   ├── checkpoint.py       # Checkpoint system
│   ├── abilities.py        # Unlockable abilities
│   └── scoring.py          # Scoring system
├── editor/
│   └── level_editor.py     # Level editor
├── rendering/
│   ├── renderer.py         # Rendering engine
│   ├── effects.py          # Visual effects
│   └── particles.py        # Particle system
└── main.py                 # Entry point
```
