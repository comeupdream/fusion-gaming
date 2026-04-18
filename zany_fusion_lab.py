#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════╗
║          Z A N Y   F U S I O N   L A B  ⚛ v1.0             ║
║  Mix science. Break reality. Discover the impossible.        ║
╚══════════════════════════════════════════════════════════════╝
Run:  python zany_fusion_lab.py
"""

import hashlib
import json
import os
import random
import sys
import time

# ── Rich optional import ──────────────────────────────────────
try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.text import Text
    from rich.prompt import Prompt, IntPrompt
    from rich.progress import Progress, SpinnerColumn, TextColumn
    from rich import box
    RICH = True
    console = Console()
except ImportError:
    RICH = False
    console = None

# ── Constants ─────────────────────────────────────────────────
VERSION       = "1.0"
SAVE_FILE     = "fusion_lab_save.json"
MAX_FUSE      = 4
MIN_FUSE      = 2

RARITY_TIERS = [
    (0,    "Common",          "white",      "⚪"),
    (200,  "Uncommon",        "green",      "🟢"),
    (400,  "Rare",            "cyan",       "🔵"),
    (600,  "Epic",            "magenta",    "🟣"),
    (800,  "Legendary",       "yellow",     "🟡"),
    (950,  "Cosmic Absurdity","bold red",   "🔴"),
]

UNLOCK_THRESHOLDS = [0, 50, 150, 350, 700]

MODES = ["normal", "deep_earth", "outer_void"]
MODE_LABELS = {
    "normal":     "🔬 Normal Lab",
    "deep_earth": "🌋 Deep Earth",
    "outer_void": "🌌 Outer Void",
}

# ── Pretty-print helpers (work with or without Rich) ──────────
def clr(text, style=""):
    """Return styled text string (Rich markup or plain)."""
    if RICH:
        return f"[{style}]{text}[/{style}]" if style else text
    return text

def cprint(text, style="", end="\n"):
    if RICH:
        console.print(text, style=style if style else None, end=end)
    else:
        print(text, end=end)

def print_panel(title, body, style="cyan"):
    if RICH:
        console.print(Panel(body, title=title, border_style=style, expand=False))
    else:
        border = "=" * 60
        print(f"\n{border}\n  {title}\n{border}\n{body}\n{border}\n")

def print_rule(title="", style="cyan"):
    if RICH:
        console.rule(f"[bold {style}]{title}[/]" if title else "")
    else:
        print(f"\n──── {title} " + "─" * max(0, 50 - len(title)) if title else "─" * 60)

def ask(prompt_text, default=None):
    if RICH:
        return Prompt.ask(prompt_text, default=default)
    suffix = f" [{default}]" if default else ""
    val = input(f"{prompt_text}{suffix}: ").strip()
    return val if val else default

def ask_int(prompt_text, default=1):
    while True:
        raw = ask(prompt_text, str(default))
        try:
            return int(raw)
        except (ValueError, TypeError):
            cprint("  ✗ Please enter a number.", "red")

def pause(msg="Press Enter to continue..."):
    if RICH:
        console.input(f"\n[dim]{msg}[/dim]")
    else:
        input(f"\n{msg}")

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def spin(label, seconds=1.2):
    """Animated spinner, falls back to dots."""
    if RICH:
        with Progress(SpinnerColumn(), TextColumn(label), transient=True, console=console) as p:
            p.add_task("", total=None)
            time.sleep(seconds)
    else:
        print(label, end="", flush=True)
        for _ in range(int(seconds * 4)):
            print(".", end="", flush=True)
            time.sleep(0.25)
        print()

# ══════════════════════════════════════════════════════════════
# CHUNK 2 — Element Database
# ══════════════════════════════════════════════════════════════
# Each element: (display_name, emoji, category, color, unlock_tier, base_chaos)
# unlock_tier maps to UNLOCK_THRESHOLDS[tier] cumulative Chaos Score needed.
# base_chaos contributes to fusion Chaos Score calculation.

CAT_META = {
    "vibration": ("Vibrations",       "🌀", "cyan"),
    "wave":      ("Waves",            "〰️",  "blue"),
    "force":     ("Forces",           "💥", "red"),
    "energy":    ("Energies/Fields",  "⚡", "yellow"),
    "phenom":    ("Phenomena",        "🔬", "magenta"),
    "state":     ("States of Matter", "🧪", "green"),
    "chem":      ("Elements",         "⚗️",  "bright_cyan"),
    "particle":  ("Particles",        "⚛️",  "bright_magenta"),
}

# fmt: off
ELEMENTS = {
    # ── Vibrations ──────────────────────────────────────────
    "vibration":          ("Vibration",               "〰️",  "vibration", "cyan",           0, 10),
    "oscillation":        ("Oscillation",             "🔄",  "vibration", "cyan",           1, 15),
    "resonance":          ("Resonance",               "🎵",  "vibration", "cyan",           2, 25),
    "mech_vib":           ("Mechanical Vibration",    "⚙️",  "vibration", "cyan",           2, 20),
    "acoustic_vib":       ("Acoustic Vibration",      "🔔",  "vibration", "cyan",           2, 22),
    "em_vib":             ("Electromagnetic Vib.",    "📡",  "vibration", "cyan",           3, 40),
    "thermal_vib":        ("Thermal Vibration",       "🌡️",  "vibration", "cyan",           3, 38),
    "quantum_vib":        ("Quantum Vibration",       "🌌",  "vibration", "bright_cyan",    4, 80),

    # ── Waves ────────────────────────────────────────────────
    "sound_waves":        ("Sound Waves",             "🔊",  "wave", "blue",           0, 12),
    "water_waves":        ("Water Waves",             "🌊",  "wave", "blue",           1, 14),
    "seismic_waves":      ("Seismic Waves",           "🌍",  "wave", "blue",           2, 30),
    "radio_waves":        ("Radio Waves",             "📻",  "wave", "blue",           1, 16),
    "microwaves":         ("Microwaves",              "📶",  "wave", "blue",           1, 18),
    "infrared":           ("Infrared Waves",          "🌂",  "wave", "red",            1, 20),
    "visible_light":      ("Visible Light",           "💡",  "wave", "yellow",         1, 18),
    "ultraviolet":        ("Ultraviolet Waves",       "☀️",  "wave", "bright_yellow",  2, 28),
    "xrays":              ("X-Rays",                  "🩻",  "wave", "white",          3, 45),
    "gamma_rays":         ("Gamma Rays",              "☢️",  "wave", "bright_red",     3, 60),
    "grav_waves":         ("Gravitational Waves",     "🌀",  "wave", "bright_blue",    3, 75),

    # ── Forces ───────────────────────────────────────────────
    "grav_force":         ("Gravitational Force",     "🌍",  "force", "red",           0, 15),
    "em_force":           ("Electromagnetic Force",   "⚡",  "force", "red",           1, 20),
    "strong_nuclear":     ("Strong Nuclear Force",    "💥",  "force", "bright_red",    3, 70),
    "weak_nuclear":       ("Weak Nuclear Force",      "🔋",  "force", "red",           3, 65),
    "electrostatic":      ("Electrostatic Force",     "🔌",  "force", "red",           2, 30),
    "mag_force":          ("Magnetic Force",          "🧲",  "force", "red",           1, 18),
    "frictional":         ("Frictional Force",        "🔧",  "force", "red",           2, 22),
    "tension":            ("Tension Force",           "🪢",  "force", "red",           2, 20),
    "normal_force":       ("Normal Force",            "📐",  "force", "red",           2, 15),
    "buoyant":            ("Buoyant Force",           "🚢",  "force", "blue",          2, 18),
    "centripetal":        ("Centripetal Force",       "🌀",  "force", "red",           2, 25),
    "drag_force":         ("Drag Force",              "💨",  "force", "red",           2, 20),
    "elastic_force":      ("Elastic Force",           "🪃",  "force", "red",           2, 22),

    # ── Energies / Fields ────────────────────────────────────
    "heat":               ("Heat",                    "🔥",  "energy", "yellow",       0, 10),
    "thermal_energy":     ("Thermal Energy",          "♨️",  "energy", "yellow",       1, 18),
    "electricity":        ("Electricity",             "⚡",  "energy", "yellow",       0, 12),
    "electrical_energy":  ("Electrical Energy",       "🔋",  "energy", "yellow",       1, 20),
    "voltage":            ("Voltage",                 "🔌",  "energy", "yellow",       1, 16),
    "current":            ("Current",                 "〽️",  "energy", "yellow",       1, 14),
    "magnetism":          ("Magnetism",               "🧲",  "energy", "yellow",       0, 12),
    "mag_field":          ("Magnetic Field",          "🌐",  "energy", "yellow",       1, 20),
    "electromagnetism":   ("Electromagnetism",        "⚛️",  "energy", "yellow",       2, 35),
    "gravity":            ("Gravity",                 "🌍",  "energy", "yellow",       0, 10),
    "kinetic_energy":     ("Kinetic Energy",          "💨",  "energy", "yellow",       1, 18),
    "potential_energy":   ("Potential Energy",        "🏔️",  "energy", "yellow",       1, 16),
    "chemical_energy":    ("Chemical Energy",         "⚗️",  "energy", "green",        2, 28),
    "nuclear_energy":     ("Nuclear Energy",          "☢️",  "energy", "bright_red",   3, 65),
    "radiant_energy":     ("Radiant Energy",          "✨",  "energy", "yellow",       2, 30),
    "sound_energy":       ("Sound Energy",            "🔊",  "energy", "yellow",       1, 15),
    "plasma_energy":      ("Plasma Energy",           "🌟",  "energy", "bright_yellow",3, 60),

    # ── Phenomena ────────────────────────────────────────────
    "pressure":           ("Pressure",                "🗜️",  "phenom", "magenta",      1, 18),
    "temperature":        ("Temperature",             "🌡️",  "phenom", "magenta",      1, 15),
    "radiation":          ("Radiation",               "☢️",  "phenom", "magenta",      2, 35),
    "ionization":         ("Ionization",              "⚡",  "phenom", "magenta",      2, 40),
    "nuclear_fusion":     ("Nuclear Fusion",          "💥",  "phenom", "bright_red",   3, 80),
    "nuclear_fission":    ("Nuclear Fission",         "💢",  "phenom", "bright_red",   3, 75),
    "chemical_reaction":  ("Chemical Reaction",       "🧪",  "phenom", "green",        2, 30),

    # ── States of Matter + Classical ────────────────────────
    "solid":              ("Solid",                   "🪨",  "state", "green",         1, 10),
    "liquid":             ("Liquid",                  "💧",  "state", "green",         1, 12),
    "gas":                ("Gas",                     "💨",  "state", "green",         1, 12),
    "plasma_state":       ("Plasma",                  "🌟",  "state", "bright_green",  2, 40),
    "bec":                ("Bose-Einstein Condensate","🧊",  "state", "bright_green",  4, 90),
    "fire":               ("Fire",                    "🔥",  "state", "green",         0, 10),
    "water":              ("Water",                   "💧",  "state", "green",         0,  8),
    "earth":              ("Earth",                   "🌍",  "state", "green",         0,  8),
    "air":                ("Air",                     "💨",  "state", "green",         0,  8),

    # ── Chemical Elements ────────────────────────────────────
    "hydrogen":           ("Hydrogen",                "🫧",  "chem", "bright_cyan",    1, 15),
    "helium":             ("Helium",                  "🎈",  "chem", "bright_cyan",    2, 18),
    "deuterium":          ("Deuterium",               "🔵",  "chem", "bright_cyan",    2, 25),
    "tritium":            ("Tritium",                 "🟣",  "chem", "bright_cyan",    2, 28),
    "carbon":             ("Carbon",                  "⬛",  "chem", "bright_cyan",    2, 20),
    "nitrogen":           ("Nitrogen",                "🔷",  "chem", "bright_cyan",    2, 20),
    "oxygen":             ("Oxygen",                  "🫁",  "chem", "bright_cyan",    1, 15),
    "neon":               ("Neon",                    "💜",  "chem", "bright_cyan",    2, 22),
    "iron":               ("Iron",                    "⚙️",  "chem", "bright_cyan",    2, 25),
    "uranium":            ("Uranium",                 "☢️",  "chem", "bright_red",     4, 85),

    # ── Subatomic Particles ──────────────────────────────────
    "photon":             ("Photon",                  "🌟",  "particle", "bright_magenta", 0, 12),
    "electron":           ("Electron",                "⚡",  "particle", "bright_magenta", 0, 12),
    "proton":             ("Proton",                  "🔴",  "particle", "bright_magenta", 1, 18),
    "neutron":            ("Neutron",                 "⚪",  "particle", "bright_magenta", 1, 18),
    "quark":              ("Quark",                   "🔮",  "particle", "bright_magenta", 2, 35),
    "gluon":              ("Gluon",                   "🫙",  "particle", "bright_magenta", 3, 55),
    "lepton":             ("Lepton",                  "🔵",  "particle", "bright_magenta", 2, 38),
    "boson":              ("Boson",                   "🌀",  "particle", "bright_magenta", 2, 45),
}
# fmt: on

STARTERS = {eid for eid, data in ELEMENTS.items() if data[5 - 1] == 0}
# index: 0=name,1=emoji,2=cat,3=color,4=unlock_tier,5=base_chaos
# (tuple index)
EL_NAME   = 0
EL_EMOJI  = 1
EL_CAT    = 2
EL_COLOR  = 3
EL_TIER   = 4
EL_CHAOS  = 5

def unlocked_elements(total_chaos: int) -> set:
    """Return set of element IDs available at given cumulative chaos."""
    available = set()
    for eid, data in ELEMENTS.items():
        threshold = UNLOCK_THRESHOLDS[data[EL_TIER]]
        if total_chaos >= threshold:
            available.add(eid)
    return available


# ══════════════════════════════════════════════════════════════
# CHUNK 3 — Word Pools for Procedural Generation
# ══════════════════════════════════════════════════════════════

POOLS = {
    "prefix_normal": [
        "Ultra", "Hyper", "Turbo", "Mega", "Omni", "Proto", "Neo",
        "Pseudo", "Quasi", "Trans", "Meta", "Para", "Infra", "Supra",
    ],
    "prefix_deep_earth": [
        "Subterranean", "Tectonic", "Molten", "Bedrock", "Cavern",
        "Geothermal", "Magma", "Abyssal", "Primordial", "Deep-Core",
    ],
    "prefix_outer_void": [
        "Cosmic", "Void-Kissed", "Nebular", "Hyperstellar", "Dark-Matter",
        "Antigravitic", "Quantum-Folded", "Event-Horizon", "Pulsar",
        "Multidimensional",
    ],
    "adj": [
        "Boogie-Woogie", "Polka-Dot", "Screaming", "Existentially-Unstable",
        "Fluorescent", "Carnivorous", "Holographic", "Hyper-Wiggly",
        "Thunderclap", "Disco-Infused", "Self-Aware", "Bewildered",
        "Aggressively-Vibrating", "Mildly-Explosive", "Unnecessarily-Large",
        "Passive-Aggressive", "Chaotically-Aligned", "Suspiciously-Calm",
        "Sentient", "Wobbly", "Quantum-Kissed", "Reverse-Engineered",
        "Left-Handed", "Caffeinated", "Magnetically-Confused",
        "Gravitationally-Challenged", "Thermally-Unhinged", "Luminous",
        "Shrieking", "Delightfully-Unstable",
    ],
    "noun": [
        "Tsunami", "Breakdance", "Accordion", "Hoedown", "Marionette",
        "Kazoo", "Opera", "Jackhammer", "Poltergeist", "Trombone",
        "Catastrophe", "Jubilee", "Fiasco", "Hullabaloo", "Brouhaha",
        "Singularity", "Paradox", "Spaghettification", "Vortex",
        "Oscillator", "Warlord", "Grandma", "Committee", "Avalanche",
        "Ruckus", "Extravaganza", "Phenomenon", "Whirlwind", "Symposium",
        "Orchestra", "Stampede", "Nebula", "Resonator", "Reactor",
    ],
    "modifier": [
        "Beast", "Engine", "Cluster", "Cascade", "Chorus", "Omelette",
        "Protocol", "Incident", "Crisis", "Situation", "Apparatus",
        "Mechanism", "Array", "Matrix", "Nexus", "Anomaly", "Flux",
        "Emission", "Wave-Function", "Collapse",
    ],
    "suffix": [
        "of Doom", "in Crisis", "of the 4th Dimension", "Mk. II",
        "Extravaganza", "Gone Wrong", "but Make It Fashion",
        "of Questionable Origin", "That Nobody Asked For",
        "as a Service", "Under Protest", "in a Trench Coat",
        "but Louder", "with Extra Steps", "Remix",
        "of Unexpected Consequences", "Situation",
        "(Do Not Touch)", "Maximum Edition",
    ],

    # Deep Earth flavor sentences
    "flavor_deep_earth": [
        "Forged in the planet's molten core, it {verb} at pressures that would flatten a submarine.",
        "Scientists drilling near {place_de} accidentally created this. They have since fled.",
        "It smells strongly of sulfur and regret.",
        "Tectonic plates have been observed nervously shuffling away from it.",
        "The ancient Mayans predicted this. They didn't say anything helpful.",
        "When exposed to limestone, it {verb} uncontrollably for up to 72 hours.",
        "Geologists refuse to classify it. They just point and back away slowly.",
        "Emerges only when {trigger_de}. Nobody has figured out how to make it stop.",
        "Deep-Earth shamans called it '{name_de}'. They also called it 'extremely our problem now'.",
        "It solved three geological mysteries and created seventeen new ones.",
    ],
    # Outer Void flavor sentences
    "flavor_outer_void": [
        "Detected first by a telescope pointed at the wrong star for 11 years.",
        "Exists partially in this dimension and partially in one with worse lighting.",
        "Causes nearby satellites to briefly transmit jazz.",
        "The universe rated this {stars}/5 stars. It did not leave a written review.",
        "Confirmed by a space probe that immediately stopped working afterward.",
        "Creates a localized region of space where gravity is merely a suggestion.",
        "Banned from {planet} by unanimous vote.",
        "Contains 0.3% dark matter and 99.7% audacity.",
        "Scientists named it after the intern who accidentally discovered it.",
        "Emits a faint hum on 1420 MHz — the hydrogen line. Nobody knows why.",
    ],
    # Normal flavor sentences
    "flavor_normal": [
        "Side effects include {side_effect}.",
        "When deployed near {thing}, it {verb} while emitting a faint smell of {food}.",
        "Banned in 7 parallel universes for {crime}.",
        "Scientists describe it as '{quote}'. They meant this as a warning.",
        "It {verb} spontaneously every {interval}. This is considered normal.",
        "The instruction manual is 4,000 pages long. Page 1 says 'Good luck'.",
        "Powers itself. Nobody is comfortable with this.",
        "Has opinions. Shares them. Cannot be stopped.",
        "Once deployed, it continues until {condition}. We recommend not deploying it.",
        "Reportedly {verb} differently on Tuesdays for reasons science cannot explain.",
    ],
    # Fill-in words for flavor templates
    "verb": [
        "vibrates aggressively", "implodes politely", "emits cursed light",
        "resonates with unknown frequencies", "spins counterclockwise",
        "reconfigures local spacetime", "unionises nearby atoms",
        "phases through walls", "harmonises with infrastructure",
        "loudly disagrees with thermodynamics",
    ],
    "side_effect": [
        "mild levitation", "seeing magnetic fields as colors",
        "uncontrollable humming of unknown melodies",
        "temporary ability to hear radio waves",
        "all your iron supplements becoming sentient",
        "brief moments of quantum clarity (not recommended)",
        "speaking exclusively in SI units",
        "excessive confidence in particle physics",
    ],
    "food": [
        "burnt toast", "ozone and cinnamon", "petrichor and bubblegum",
        "ionized air and regret", "sulfur and vanilla",
        "that weird smell before a thunderstorm",
    ],
    "thing": [
        "a refrigerator", "a government building", "a jazz band",
        "a moderately-priced sedan", "a confused pigeon",
        "unrelated lab equipment", "an unsuspecting intern",
    ],
    "crime": [
        "being too loud on a quantum level",
        "violating conservation of momentum at a party",
        "unauthorized reality warping",
        "thermodynamic insubordination",
        "existing in a frequency that annoys dark matter",
    ],
    "quote": [
        "not our problem anymore", "theoretically containable",
        "fine, probably", "well within acceptable chaos margins",
        "scientifically unprecedented and personally offensive",
    ],
    "interval": [
        "17 seconds", "prime-numbered minutes",
        "whenever Mercury is in retrograde",
        "each time someone says 'quantum'",
    ],
    "condition": [
        "it gets bored", "the universe apologizes",
        "someone plays it a lullaby", "fiscal year end",
    ],
    "place_de": [
        "the Mariana Trench", "beneath Yellowstone",
        "a Chilean copper mine", "below the Sahara",
    ],
    "trigger_de": [
        "magma exceeds 1400°C", "two tectonic plates argue",
        "a geologist looks directly at it",
        "seismic activity hits 4.0 or higher",
    ],
    "name_de": [
        "Tlāloc's Mistake", "The Earth's Complaint",
        "That Which Rumbles", "Grandmother Core's Secret",
    ],
    "planet": [
        "Neptune", "the second moon of Jupiter",
        "any planet with a reasonable atmosphere",
        "Mars (again)",
    ],
    "stars": ["1", "2", "0", "-3", "∞/10"],
}

DEPLOY_EFFECTS = [
    "Nearby magnets perform a synchronised swimming routine.",
    "Temporarily reverses local gravity for anything lighter than a hamster.",
    "All electrons in a 3m radius take a 10-minute break.",
    "Converts 0.001% of surrounding matter into extremely loud jazz.",
    "Makes every compass in the building spin like a DJ's record.",
    "Emits a pulse that convinces nearby rocks they can fly. They cannot.",
    "Causes the Schrödinger effect on every sandwich within 5 metres.",
    "Unlocks a hidden frequency that only confused pigeons can hear.",
    "Briefly makes gravity opt-in rather than opt-out.",
    "Forces all nearby particles to form an orderly queue.",
    "Broadcasts your location to every radio station within 200km.",
    "Increases local entropy by exactly enough to lose your keys.",
    "Makes water temporarily forget it's supposed to flow downhill.",
    "Convinces photons to take a slightly scenic route.",
    "Creates a small region where the speed of light is a recommendation.",
    "All nearby metals briefly gain a strong opinion about jazz.",
    "Ionises the air in a pattern that vaguely resembles a duck.",
    "Resonates with the Earth's core. The Earth is annoyed.",
    "Causes a 0.3-second interruption in local causality.",
    "Generates a field that makes socks go missing 40% faster.",
]


# ══════════════════════════════════════════════════════════════
# CHUNK 4 — God-Tier Easter Egg Recipes
# ══════════════════════════════════════════════════════════════
# Key = frozenset of element IDs (2-4). Order doesn't matter.
# Value = dict with name, emoji, rarity_override, chaos, description, deploy.

EASTER_EGGS = {
    frozenset({"gamma_rays", "grav_waves", "quantum_vib"}): {
        "name":    "The Singularity Breakdance",
        "emoji":   "🕳️💃",
        "chaos":   1000,
        "rarity":  "Cosmic Absurdity",
        "desc":    (
            "A gravitational anomaly that collapses into itself while "
            "simultaneously performing an impeccable breakdance routine. "
            "Physicists have wept. Choreographers are intrigued. "
            "The universe filed a formal complaint."
        ),
        "deploy":  "Warps the local dancefloor by 0.4 Schwarzschild radii. Everyone moonwalks involuntarily.",
    },
    frozenset({"fire", "water", "earth", "air"}): {
        "name":    "Primordial Soup of the Demiurge",
        "emoji":   "🍲✨",
        "chaos":   850,
        "rarity":  "Legendary",
        "desc":    (
            "The original recipe. Combine all four classical elements and "
            "apparently you get a lukewarm broth that smells like thunderstorms "
            "and tastes like the concept of time. The ancient Greeks were "
            "oddly proud of this discovery."
        ),
        "deploy":  "Spontaneously generates a small ecosystem. It immediately develops agriculture and asks difficult questions.",
    },
    frozenset({"hydrogen", "deuterium", "tritium", "nuclear_fusion"}): {
        "name":    "Star in a Bottle",
        "emoji":   "⭐🍾",
        "chaos":   980,
        "rarity":  "Cosmic Absurdity",
        "desc":    (
            "You have successfully miniaturised a stellar fusion reaction "
            "into a handheld container. The bottle is warm. Very warm. "
            "Concerningly warm. The label says 'Do Not Microwave'. "
            "You were not going to microwave it but now you're thinking about it."
        ),
        "deploy":  "Outputs 3.8×10²⁶ watts of luminosity. Briefly. Very briefly.",
    },
    frozenset({"bec", "quantum_vib", "gluon"}): {
        "name":    "Entangled Soul Jazz Quartet",
        "emoji":   "🎷🌀",
        "chaos":   920,
        "rarity":  "Cosmic Absurdity",
        "desc":    (
            "Four quantum-entangled particles spontaneously organized into a "
            "jazz ensemble. They play exclusively in superposition — "
            "simultaneously performing and not performing, and somehow "
            "both versions are critically acclaimed."
        ),
        "deploy":  "Collapses the local wave function into a 7/8 time signature. Audiences are confused but receptive.",
    },
    frozenset({"sound_waves", "plasma_state", "resonance"}): {
        "name":    "The Screaming Sun",
        "emoji":   "☀️😱",
        "chaos":   890,
        "rarity":  "Cosmic Absurdity",
        "desc":    (
            "Plasma resonating at acoustic frequencies produces a sound "
            "the sun has apparently been making this whole time — "
            "we just couldn't hear it. Now we can. It is screaming. "
            "It has always been screaming. Sleep well."
        ),
        "deploy":  "Emits a solar scream at 5.5 mHz. Nearby helium becomes existentially distressed.",
    },
    frozenset({"photon", "boson", "em_force"}): {
        "name":    "The Light That Knows Your Name",
        "emoji":   "💡👁️",
        "chaos":   870,
        "rarity":  "Legendary",
        "desc":    (
            "A photon-boson interaction mediated by the electromagnetic force "
            "created a beam of light with personal information about you specifically. "
            "It has not shared this information. It is biding its time."
        ),
        "deploy":  "Illuminates your secrets. Literally. They glow faintly in the dark for 48 hours.",
    },
    frozenset({"uranium", "nuclear_fission", "strong_nuclear", "weak_nuclear"}): {
        "name":    "The Oops Reactor",
        "emoji":   "☢️😬",
        "chaos":   999,
        "rarity":  "Cosmic Absurdity",
        "desc":    (
            "Congratulations. You have combined uranium, fission, and both nuclear forces. "
            "The lead-lined lab notebook entry for this discovery consists entirely of "
            "the word 'OOPS' written 47 times in increasingly large letters."
        ),
        "deploy":  "Generates 9,000 MeV of 'I probably should have thought this through' energy.",
    },
    frozenset({"gravity", "quantum_vib", "bec"}): {
        "name":    "Gravity's Awkward Apology",
        "emoji":   "🌍🙈",
        "chaos":   810,
        "rarity":  "Legendary",
        "desc":    (
            "When quantum vibration destabilises a Bose-Einstein condensate near "
            "a gravitational field, gravity briefly becomes apologetic. "
            "Objects fall upward, then sideways, then hover in place "
            "while the universe figures out how to save face."
        ),
        "deploy":  "Local gravity issues a formal written apology and takes a 12-minute leave of absence.",
    },
    frozenset({"seismic_waves", "iron", "mag_field"}): {
        "name":    "Earth's Magnetic Tantrum",
        "emoji":   "🌍😤🧲",
        "chaos":   760,
        "rarity":  "Legendary",
        "desc":    (
            "Seismic activity agitating the iron core while a magnetic field "
            "is present causes the Earth to have what geophysicists technically "
            "call 'a moment'. Compasses spin. Auroras appear at the equator. "
            "The planet posts a passive-aggressive status update."
        ),
        "deploy":  "Flips magnetic north to somewhere near Belgium. GPS apps are furious.",
    },
    frozenset({"electricity", "magnetism", "visible_light", "pressure"}): {
        "name":    "Maxwell's Haunted Equations",
        "emoji":   "👻📐",
        "chaos":   830,
        "rarity":  "Legendary",
        "desc":    (
            "James Clerk Maxwell appears briefly as a holographic ghost "
            "to express mixed feelings about how you've used his life's work. "
            "He gestures at the equations. He sighs. He vanishes. "
            "The equations remain, glowing, slightly accusatory."
        ),
        "deploy":  "Summons the ghost of a 19th-century physicist to passive-aggressively correct your maths.",
    },
    frozenset({"vibration", "oscillation", "resonance", "acoustic_vib"}): {
        "name":    "Resonance Cascade of Mild Inconvenience",
        "emoji":   "🔔📳",
        "chaos":   780,
        "rarity":  "Legendary",
        "desc":    (
            "A perfect harmony of vibrational modes creates a resonance cascade "
            "that is technically world-ending but in a very polite, "
            "low-key manner. Windows rattle. Coffee spills. A bridge in Latvia "
            "hums an F-sharp. Everything is fine."
        ),
        "deploy":  "Rattles every glass surface within 500m. Zero casualties. Maximum inconvenience.",
    },
    frozenset({"xrays", "gamma_rays", "radiation", "ionization"}): {
        "name":    "The Glowing Strongly",
        "emoji":   "🟢☢️",
        "chaos":   910,
        "rarity":  "Cosmic Absurdity",
        "desc":    (
            "A convergence of X-rays, gamma radiation, and ionization events "
            "produces something that glows. Strongly. Persistently. "
            "In colors the visible spectrum had not previously included. "
            "The safety office has been notified. They have also started glowing."
        ),
        "deploy":  "Everything in a 10m radius achieves bioluminescence. The health inspector is on the way.",
    },
    frozenset({"electron", "proton", "neutron", "quark"}): {
        "name":    "Atom, but Make It Dramatic",
        "emoji":   "⚛️🎭",
        "chaos":   700,
        "rarity":  "Epic",
        "desc":    (
            "You have assembled the fundamental components of matter "
            "and somehow made the whole process extremely theatrical. "
            "The electron insists on orbiting dramatically. "
            "The nucleus broods. The quark has a monologue prepared."
        ),
        "deploy":  "Stages a one-atom performance of Hamlet. It takes 40 femtoseconds. Every version is a tragedy.",
    },
    frozenset({"thermal_energy", "pressure", "chemical_reaction", "carbon"}): {
        "name":    "Deep-Earth Birthday Cake",
        "emoji":   "🎂🌋",
        "chaos":   650,
        "rarity":  "Epic",
        "desc":    (
            "At extreme pressures, high temperatures catalyze carbon into "
            "a layered crystalline structure that resembles, uncannily, "
            "a birthday cake. It is not edible. It is worth $4.3 million. "
            "Happy birthday, nobody asked for this."
        ),
        "deploy":  "Crystallises ambient carbon into a diamond-lattice confection. Geologists celebrate. Dentists worry.",
    },
    frozenset({"boson", "lepton", "gluon", "quark"}): {
        "name":    "The Standard Model Complaint Form",
        "emoji":   "📋⚛️",
        "chaos":   960,
        "rarity":  "Cosmic Absurdity",
        "desc":    (
            "Combining all four fundamental particle families generates a "
            "formal bureaucratic document submitted to the universe "
            "requesting clarification on several outstanding issues "
            "with how physics has been implemented. "
            "The universe has not yet responded. It is marked as 'read'."
        ),
        "deploy":  "Files a grievance with spacetime. Processing time: 13.8 billion years.",
    },
}


# ══════════════════════════════════════════════════════════════
# CHUNK 5 — Fusion Engine
# ══════════════════════════════════════════════════════════════

def _seed(element_ids: list[str]) -> int:
    """Deterministic seed from sorted element IDs."""
    key = "+".join(sorted(element_ids))
    return int(hashlib.md5(key.encode()).hexdigest(), 16) % (2**32)


def _pick(rng: random.Random, pool: list) -> str:
    return rng.choice(pool)


def _fill_template(rng: random.Random, template: str) -> str:
    """Replace {key} placeholders with random pool entries."""
    import re
    def replacer(m):
        key = m.group(1)
        pool = POOLS.get(key, [m.group(0)])
        return _pick(rng, pool)
    return re.sub(r"\{(\w+)\}", replacer, template)


def _rarity_from_chaos(chaos: int) -> tuple[str, str, str]:
    """Return (label, color, emoji) for a chaos score."""
    result = RARITY_TIERS[0]
    for threshold, label, color, emoji in RARITY_TIERS:
        if chaos >= threshold:
            result = (threshold, label, color, emoji)
    return result[1], result[2], result[3]


def compute_chaos(element_ids: list[str]) -> int:
    """
    Chaos = sum of base_chaos values × count_bonus × diversity_bonus,
    capped at 1000 (easter eggs can override to exact values).
    """
    base = sum(ELEMENTS[eid][EL_CHAOS] for eid in element_ids if eid in ELEMENTS)
    count_bonus = 1.0 + 0.15 * (len(element_ids) - 2)   # +15% per extra element
    cats = {ELEMENTS[eid][EL_CAT] for eid in element_ids if eid in ELEMENTS}
    diversity_bonus = 1.0 + 0.10 * (len(cats) - 1)       # +10% per extra category
    raw = int(base * count_bonus * diversity_bonus)
    return min(raw, 999)


def generate_name(rng: random.Random, mode: str, element_ids: list[str]) -> str:
    # Build: [prefix] [adj] [el_name fragment] [noun] [modifier] [suffix]
    prefix_pool = (POOLS[f"prefix_{mode}"] if mode != "normal"
                   else POOLS["prefix_normal"])
    parts = []
    # 70% chance to include a prefix
    if rng.random() < 0.70:
        parts.append(_pick(rng, prefix_pool))
    parts.append(_pick(rng, POOLS["adj"]))
    # Embed one of the input element names (short form) — sort first for determinism
    anchor = ELEMENTS[rng.choice(sorted(element_ids))][EL_NAME]
    parts.append(anchor)
    parts.append(_pick(rng, POOLS["noun"]))
    # 50% chance modifier
    if rng.random() < 0.50:
        parts.append(_pick(rng, POOLS["modifier"]))
    # 60% chance suffix
    if rng.random() < 0.60:
        parts.append(_pick(rng, POOLS["suffix"]))
    return " ".join(parts)


def generate_flavor(rng: random.Random, mode: str) -> str:
    pool_key = f"flavor_{mode}" if mode != "normal" else "flavor_normal"
    template = _pick(rng, POOLS[pool_key])
    return _fill_template(rng, template)


def fuse(element_ids: list[str], mode: str) -> dict:
    """
    Core fusion function. Returns a creation dict:
      name, emoji, chaos, rarity, rarity_color, rarity_emoji,
      description, deploy, inputs, is_easter_egg
    """
    key = frozenset(element_ids)

    # ── Check easter eggs first ──────────────────────────────
    if key in EASTER_EGGS:
        egg = EASTER_EGGS[key]
        r, rc, re_ = _rarity_from_chaos(egg["chaos"])
        return {
            "name":         egg["name"],
            "emoji":        egg["emoji"],
            "chaos":        egg["chaos"],
            "rarity":       egg["rarity"],
            "rarity_color": rc,
            "rarity_emoji": re_,
            "description":  egg["desc"],
            "deploy":       egg["deploy"],
            "inputs":       list(element_ids),
            "is_easter_egg": True,
        }

    # ── Procedural generation ────────────────────────────────
    rng = random.Random(_seed(element_ids))
    chaos = compute_chaos(element_ids)

    # Rarity boost roll — 15% chance to spike up one tier
    if rng.random() < 0.15:
        chaos = min(chaos + rng.randint(80, 180), 999)

    rarity, rarity_color, rarity_emoji = _rarity_from_chaos(chaos)
    name    = generate_name(rng, mode, element_ids)
    flavor  = generate_flavor(rng, mode)
    deploy  = _pick(rng, DEPLOY_EFFECTS)

    # Emoji: blend emojis from input elements
    input_emojis = [ELEMENTS[eid][EL_EMOJI] for eid in element_ids if eid in ELEMENTS]
    emoji = "".join(rng.sample(input_emojis, min(2, len(input_emojis))))

    return {
        "name":         name,
        "emoji":        emoji,
        "chaos":        chaos,
        "rarity":       rarity,
        "rarity_color": rarity_color,
        "rarity_emoji": rarity_emoji,
        "description":  flavor,
        "deploy":       deploy,
        "inputs":       sorted(element_ids),
        "is_easter_egg": False,
    }


# ══════════════════════════════════════════════════════════════
# CHUNK 6 — Fusion Chamber UI
# ══════════════════════════════════════════════════════════════

def display_result_card(creation: dict):
    """Render a creation result card."""
    rc  = creation["rarity_color"]
    re_ = creation["rarity_emoji"]
    egg_banner = " ⭐ GOD-TIER EASTER EGG ⭐" if creation["is_easter_egg"] else ""

    if RICH:
        t = Text()
        t.append(f"\n  {creation['emoji']}  ", style="bold")
        t.append(creation["name"], style=f"bold {rc}")
        t.append(egg_banner, style="bold yellow")
        t.append(f"\n\n  {re_} Rarity:  ", style="dim")
        t.append(creation["rarity"], style=f"bold {rc}")
        t.append(f"     ⚡ Chaos Score:  ", style="dim")
        t.append(str(creation["chaos"]), style="bold yellow")
        t.append(f"\n\n  📖 ", style="dim")
        t.append(creation["description"], style="italic")
        t.append(f"\n\n  🚀 Deploy: ", style="bold cyan")
        t.append(creation["deploy"], style="cyan")
        border = "bold " + rc
        console.print(Panel(t, border_style=border, expand=False, padding=(0, 2)))
    else:
        print("\n" + "=" * 65)
        print(f"  {creation['emoji']}  {creation['name']}{egg_banner}")
        print(f"  Rarity: {creation['rarity']}   Chaos: {creation['chaos']}")
        print(f"\n  {creation['description']}")
        print(f"\n  DEPLOY: {creation['deploy']}")
        print("=" * 65)


def show_elements_table(available_ids: list[str], state: dict):
    """Print a numbered table of available elements, grouped by category."""
    indexed = {}  # num -> eid
    idx = 1
    cats_seen = {}
    for eid in sorted(available_ids, key=lambda e: (ELEMENTS[e][EL_CAT], ELEMENTS[e][EL_NAME])):
        cats_seen.setdefault(ELEMENTS[eid][EL_CAT], []).append(eid)

    if RICH:
        table = Table(
            title="🧪 Available Elements",
            box=box.SIMPLE_HEAVY,
            border_style="cyan",
            show_header=True,
        )
        table.add_column("#",    style="dim", width=4)
        table.add_column("",    width=3)
        table.add_column("Name", style="bold")
        table.add_column("Category", style="dim")
        table.add_column("Chaos", style="yellow", justify="right")

        current_cat = None
        for cat, eids in cats_seen.items():
            for eid in eids:
                d = ELEMENTS[eid]
                if cat != current_cat:
                    cat_label, cat_icon, cat_color = CAT_META[cat]
                    table.add_section()
                    current_cat = cat
                table.add_row(
                    str(idx), d[EL_EMOJI], d[EL_NAME],
                    CAT_META[d[EL_CAT]][0], str(d[EL_CHAOS]),
                    style=d[EL_COLOR],
                )
                indexed[idx] = eid
                idx += 1
        console.print(table)
    else:
        current_cat = None
        for cat, eids in cats_seen.items():
            cat_label = CAT_META[cat][0]
            if cat != current_cat:
                print(f"\n  ── {cat_label} ──")
                current_cat = cat
            for eid in eids:
                d = ELEMENTS[eid]
                print(f"  {idx:>3}. {d[EL_EMOJI]} {d[EL_NAME]:<35} chaos:{d[EL_CHAOS]}")
                indexed[idx] = eid
                idx += 1
    return indexed


def fusion_chamber(state: dict):
    """Interactive fusion chamber session."""
    clear()
    print_rule("⚗️  FUSION CHAMBER", "magenta")
    available = sorted(unlocked_elements(state["total_chaos"]))
    if len(available) < 2:
        cprint("  Not enough elements unlocked. Keep fusing to unlock more!", "red")
        pause()
        return

    indexed = show_elements_table(available, state)
    total = len(indexed)

    cprint(f"\n  Select {MIN_FUSE}–{MAX_FUSE} elements by number (comma-separated, e.g. 1,3,7)", "dim")
    cprint("  Or press Enter to cancel.\n", "dim")

    raw = ask("  Your selection")
    if not raw or not raw.strip():
        return

    try:
        chosen_nums = [int(x.strip()) for x in raw.split(",")]
    except ValueError:
        cprint("  ✗ Invalid input. Use numbers separated by commas.", "red")
        pause()
        return

    if not (MIN_FUSE <= len(chosen_nums) <= MAX_FUSE):
        cprint(f"  ✗ Choose between {MIN_FUSE} and {MAX_FUSE} elements.", "red")
        pause()
        return

    invalid = [n for n in chosen_nums if n not in indexed]
    if invalid:
        cprint(f"  ✗ Unknown numbers: {invalid}", "red")
        pause()
        return

    selected_ids = [indexed[n] for n in chosen_nums]
    selected_names = [ELEMENTS[eid][EL_NAME] for eid in selected_ids]

    cprint(f"\n  Fusing: {' + '.join(selected_names)}", "bold cyan")
    spin("  ⚗️  Initiating fusion sequence", 0.8)
    spin("  💥 Destabilising quantum field", 0.6)
    spin("  🌀 Containing the anomaly", 0.7)

    creation = fuse(selected_ids, state["mode"])

    # Tally chaos and discoveries
    state["total_chaos"] += creation["chaos"]
    cid = "+".join(sorted(selected_ids))
    is_new = cid not in state["discovery_log"]
    if is_new:
        state["discovery_log"][cid] = creation
        state["inventory"].append(creation)
        new_unlocks = check_unlocks(state)
    else:
        state["inventory"].append(creation)
        new_unlocks = []

    display_result_card(creation)

    if is_new:
        cprint("\n  🎉 NEW DISCOVERY added to your Codex!", "bold green")
    else:
        cprint("\n  (Already in your Codex — added to inventory anyway.)", "dim")

    for unlocked_id in new_unlocks:
        d = ELEMENTS[unlocked_id]
        cprint(f"\n  🔓 UNLOCKED: {d[EL_EMOJI]} {d[EL_NAME]} — now available in the chamber!", "bold yellow")

    pause()
    save_game(state)


# ══════════════════════════════════════════════════════════════
# CHUNK 7 — Inventory, Discovery Log, Unlock Progression
# ══════════════════════════════════════════════════════════════

def check_unlocks(state: dict) -> list[str]:
    """Return newly unlocked element IDs given updated total_chaos."""
    prev = state.get("_prev_unlocked", set())
    now  = unlocked_elements(state["total_chaos"])
    new  = sorted(now - prev)
    state["_prev_unlocked"] = now
    return new


def show_inventory(state: dict):
    clear()
    print_rule("🗃️  INVENTORY", "yellow")
    inv = state["inventory"]
    if not inv:
        cprint("  Your inventory is empty. Start fusing!", "dim")
        pause()
        return

    if RICH:
        table = Table(box=box.SIMPLE, border_style="yellow", show_header=True)
        table.add_column("#",       width=4,  style="dim")
        table.add_column("",        width=4)
        table.add_column("Name",    style="bold", min_width=30)
        table.add_column("Rarity",  min_width=16)
        table.add_column("Chaos",   justify="right", style="yellow")
        for i, c in enumerate(inv, 1):
            table.add_row(
                str(i), c["emoji"], c["name"],
                f"[{c['rarity_color']}]{c['rarity']}[/]",
                str(c["chaos"]),
            )
        console.print(table)
    else:
        for i, c in enumerate(inv, 1):
            print(f"  {i:>3}. {c['emoji']} {c['name']:<38} {c['rarity']:<20} chaos:{c['chaos']}")

    cprint(f"\n  Total items: {len(inv)}", "dim")

    # Deploy option
    raw = ask("\n  Enter item # to deploy its effect, or Enter to go back", "")
    if raw and raw.strip().isdigit():
        n = int(raw.strip())
        if 1 <= n <= len(inv):
            item = inv[n - 1]
            cprint(f"\n  🚀 DEPLOYING: {item['emoji']} {item['name']}", "bold cyan")
            cprint(f"\n  ➤ {item['deploy']}", "cyan")
        else:
            cprint("  ✗ Invalid number.", "red")
    pause()


def show_codex(state: dict):
    clear()
    print_rule("📚  CODEX — Discovery Log", "magenta")
    log = state["discovery_log"]
    if not log:
        cprint("  Nothing discovered yet. Get in the chamber!", "dim")
        pause()
        return

    discoveries = list(log.values())
    discoveries.sort(key=lambda c: -c["chaos"])

    if RICH:
        table = Table(box=box.SIMPLE, border_style="magenta", show_header=True)
        table.add_column("#",      width=4, style="dim")
        table.add_column("",       width=4)
        table.add_column("Name",   style="bold", min_width=32)
        table.add_column("Rarity", min_width=16)
        table.add_column("Chaos",  justify="right", style="yellow")
        table.add_column("🥚",    width=3)
        for i, c in enumerate(discoveries, 1):
            egg = "⭐" if c["is_easter_egg"] else ""
            table.add_row(
                str(i), c["emoji"], c["name"],
                f"[{c['rarity_color']}]{c['rarity']}[/]",
                str(c["chaos"]), egg,
            )
        console.print(table)
        console.print(f"\n  [dim]Total unique discoveries: {len(discoveries)}[/dim]")
    else:
        for i, c in enumerate(discoveries, 1):
            egg = " ⭐" if c["is_easter_egg"] else ""
            print(f"  {i:>3}. {c['emoji']} {c['name']:<36} {c['rarity']:<20} {c['chaos']}{egg}")
        print(f"\n  Total unique discoveries: {len(discoveries)}")

    pause()


def show_stats(state: dict):
    clear()
    print_rule("📊  LAB STATS", "cyan")
    inv  = state["inventory"]
    log  = state["discovery_log"]
    avail = len(unlocked_elements(state["total_chaos"]))
    egg_count = sum(1 for c in log.values() if c["is_easter_egg"])

    lines = [
        f"  Total fusions performed : {len(inv)}",
        f"  Unique discoveries      : {len(log)}",
        f"  God-tier easter eggs    : {egg_count}",
        f"  Cumulative Chaos Score  : {state['total_chaos']}",
        f"  Elements unlocked       : {avail} / {len(ELEMENTS)}",
        f"  Active mode             : {MODE_LABELS[state['mode']]}",
    ]
    if inv:
        best = max(inv, key=lambda c: c["chaos"])
        lines.append(f"  Highest Chaos creation  : {best['emoji']} {best['name']} ({best['chaos']})")

    for line in lines:
        cprint(line, "cyan" if RICH else "")
    pause()


# ══════════════════════════════════════════════════════════════
# CHUNK 8 — Mode Toggle (Deep Earth / Outer Void / Normal)
# ══════════════════════════════════════════════════════════════

def toggle_mode(state: dict):
    clear()
    print_rule("🌐  LAB MODE", "green")
    cprint("  Choose your lab's dimensional alignment:\n", "dim")
    for i, m in enumerate(MODES, 1):
        active = " ◀ ACTIVE" if m == state["mode"] else ""
        cprint(f"  {i}. {MODE_LABELS[m]}{active}", "bold" if m == state["mode"] else "")
    raw = ask("\n  Select mode (1-3), or Enter to cancel", "")
    if raw and raw.strip().isdigit():
        n = int(raw.strip())
        if 1 <= n <= len(MODES):
            state["mode"] = MODES[n - 1]
            cprint(f"\n  ✓ Mode set to {MODE_LABELS[state['mode']]}", "green")
            save_game(state)
    pause()


# ══════════════════════════════════════════════════════════════
# CHUNK 9 — Save / Load
# ══════════════════════════════════════════════════════════════

def new_state() -> dict:
    base = unlocked_elements(0)
    return {
        "inventory":      [],
        "discovery_log":  {},   # key -> creation dict
        "total_chaos":    0,
        "mode":           "normal",
        "_prev_unlocked": base,
    }


def save_game(state: dict):
    data = {
        "inventory":     state["inventory"],
        "discovery_log": state["discovery_log"],
        "total_chaos":   state["total_chaos"],
        "mode":          state["mode"],
    }
    try:
        with open(SAVE_FILE, "w") as f:
            json.dump(data, f, indent=2)
    except OSError as e:
        cprint(f"  ⚠ Could not save: {e}", "red")


def load_game() -> dict:
    if not os.path.exists(SAVE_FILE):
        return new_state()
    try:
        with open(SAVE_FILE) as f:
            data = json.load(f)
        state = new_state()
        state["inventory"]     = data.get("inventory", [])
        state["discovery_log"] = data.get("discovery_log", {})
        state["total_chaos"]   = data.get("total_chaos", 0)
        state["mode"]          = data.get("mode", "normal")
        state["_prev_unlocked"] = unlocked_elements(state["total_chaos"])
        return state
    except (json.JSONDecodeError, KeyError, OSError) as e:
        cprint(f"  ⚠ Save file corrupted ({e}). Starting fresh.", "red")
        return new_state()


# ══════════════════════════════════════════════════════════════
# CHUNK 10 — Main Menu, Help, Mad Science Tips
# ══════════════════════════════════════════════════════════════

TIPS = [
    "Tip: Combine elements from different categories for a diversity Chaos bonus.",
    "Tip: 4-element fusions get a 45% Chaos multiplier over 2-element fusions.",
    "Tip: Some god-tier easter eggs require very rare elements — unlock them first.",
    "Tip: Deep Earth mode makes all flavor text taste of sulfur and ambition.",
    "Tip: Outer Void mode descriptions mention your local solar system by name.",
    "Tip: Chaos Score > 350 unlocks X-Rays, Gamma Rays, and Gravitational Waves.",
    "Tip: Bose-Einstein Condensate only unlocks at Chaos ≥ 700. It's worth it.",
    "Tip: The Singularity Breakdance requires Gamma Rays + Grav Waves + Quantum Vib.",
    "Tip: Duplicate fusions still add to your inventory. Hoard freely.",
    "Tip: Deploy effects are cosmetic but extremely important to your self-esteem.",
    "Tip: Carbon + Pressure + Heat does something geologists find suspicious.",
    "Tip: Combining all four classical elements (Fire+Water+Earth+Air) is… special.",
    "Tip: Uranium is locked behind Chaos ≥ 700 for obvious reasons.",
    "Tip: The Standard Model Complaint Form requires ALL four particle families.",
    "Tip: A 15% chance every fusion gives a rarity spike. Chase the Cosmic Absurdity.",
]

HELP_TEXT = """
  FUSION LAB — HOW TO PLAY
  ─────────────────────────────────────────────────────────────
  1. Open the FUSION CHAMBER (F) from the main menu.
  2. Pick 2–4 elements from your available palette.
  3. Press FUSE and watch reality politely unravel.
  4. Every fusion creates a named, rated invention with a
     deployable special effect.
  5. Your Chaos Score grows with every fusion, unlocking
     rarer elements for even more explosive combinations.
  6. Find all 15 god-tier Easter Eggs for maximum bragging rights.
  7. Switch modes (M) to change the flavor of every description:
       🔬 Normal Lab   — standard unhinged science
       🌋 Deep Earth   — subterranean, geothermal, primordial
       🌌 Outer Void   — cosmic, nebular, existentially vast
  8. Progress is auto-saved after every fusion.
  ─────────────────────────────────────────────────────────────
  RARITY TIERS (by Chaos Score):
    ⚪ Common (0+)     🟢 Uncommon (200+)   🔵 Rare (400+)
    🟣 Epic (600+)     🟡 Legendary (800+)  🔴 Cosmic Absurdity (950+)
  ─────────────────────────────────────────────────────────────
"""

LOGO = r"""
  ███████╗██╗   ██╗███████╗██╗ ██████╗ ███╗   ██╗
  ██╔════╝██║   ██║██╔════╝██║██╔═══██╗████╗  ██║
  █████╗  ██║   ██║███████╗██║██║   ██║██╔██╗ ██║
  ██╔══╝  ██║   ██║╚════██║██║██║   ██║██║╚██╗██║
  ██║     ╚██████╔╝███████║██║╚██████╔╝██║ ╚████║
  ╚═╝      ╚═════╝ ╚══════╝╚═╝ ╚═════╝ ╚═╝  ╚═══╝
           ⚗️  L A B  —  mix science, break reality
"""


def show_header(state: dict):
    if RICH:
        console.print(f"[bold cyan]{LOGO}[/bold cyan]")
        console.print(
            f"  [dim]Mode:[/dim] [bold]{MODE_LABELS[state['mode']]}[/bold]   "
            f"[dim]Chaos:[/dim] [yellow]{state['total_chaos']}[/yellow]   "
            f"[dim]Discoveries:[/dim] [green]{len(state['discovery_log'])}[/green]   "
            f"[dim]Inventory:[/dim] [white]{len(state['inventory'])}[/white]\n"
        )
    else:
        print(LOGO)
        print(
            f"  Mode: {MODE_LABELS[state['mode']]}  "
            f"Chaos: {state['total_chaos']}  "
            f"Discoveries: {len(state['discovery_log'])}  "
            f"Inventory: {len(state['inventory'])}\n"
        )


def show_help():
    clear()
    if RICH:
        console.print(Panel(HELP_TEXT, title="📖 Help", border_style="cyan", expand=False))
    else:
        print(HELP_TEXT)
    pause()


def show_tip():
    tip = random.choice(TIPS)
    cprint(f"\n  💡 {tip}", "dim italic" if RICH else "")


# ══════════════════════════════════════════════════════════════
# CHUNK 11 — Main Game Loop
# ══════════════════════════════════════════════════════════════

MENU_ITEMS = [
    ("F", "Fusion Chamber  ⚗️",  fusion_chamber),
    ("I", "Inventory       🗃️",  show_inventory),
    ("C", "Codex           📚",  show_codex),
    ("S", "Stats           📊",  show_stats),
    ("M", "Switch Mode     🌐",  toggle_mode),
    ("H", "Help            📖",  show_help),
    ("Q", "Quit",                None),
]


def main_menu(state: dict):
    while True:
        clear()
        show_header(state)
        print_rule("MAIN MENU", "cyan")
        for key, label, _ in MENU_ITEMS:
            cprint(f"  [{key}]  {label}", "bold" if key == "F" else "")
        show_tip()
        cprint("\n", "")

        choice = ask("  Command").strip().upper()

        if choice == "Q":
            cprint("\n  Thanks for breaking science with us. Goodbye!\n", "bold cyan")
            break
        elif choice == "H":
            show_help()
        else:
            for key, _, fn in MENU_ITEMS:
                if choice == key and fn:
                    fn(state)
                    break
            else:
                cprint("  ✗ Unknown command.", "red")
                time.sleep(0.8)


def main():
    state = load_game()
    if state["total_chaos"] == 0 and not state["inventory"]:
        clear()
        if RICH:
            console.print(f"[bold cyan]{LOGO}[/bold cyan]")
            console.print(Panel(
                "[bold]Welcome to Zany Fusion Lab![/bold]\n\n"
                "You are a mad scientist with too much equipment and "
                "not enough adult supervision.\n\n"
                "Fuse real science concepts to create [bold yellow]completely unhinged inventions[/bold yellow].\n"
                "Every combination generates something new.\n"
                "Some combinations are [bold red]god-tier easter eggs[/bold red]. Find them all.\n\n"
                "[dim]Pro tip: start with F → Fusion Chamber[/dim]",
                title="🧪 First Launch",
                border_style="green",
                expand=False,
            ))
        else:
            print(LOGO)
            print("  Welcome to Zany Fusion Lab!")
            print("  Fuse science concepts into unhinged inventions.\n")
        pause("  Press Enter to begin your descent into scientific madness...")

    main_menu(state)


if __name__ == "__main__":
    main()
