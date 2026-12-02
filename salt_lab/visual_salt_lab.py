import math
import random
import streamlit as st

CATIONS = {
    "NH4+": {
        "name": "Ammonium",
        "q": 1,
        "sym": "NH4",
        "poly": True,
        "col": "#FFFFFF",
        "app": "White crystalline solid",
        "flame": (
            "#2563EB",
            "No characteristic flame color (remains standard blue).",
        ),
        "tests": {
            "naoh_heat": {
                "obs": (
                    "Colorless gas with pungent ammoniacal smell evolved;"
                    " turns moist red litmus paper blue."
                ),
                "liq": "#E0F2FE",
                "ppt": None,
                "gas": "ammonia",
            },
            "nessler": {
                "obs": "Reddish-brown precipitate / coloration formed.",
                "liq": "#FEF3C7",
                "ppt": "#9A3412",
                "gas": None,
            },
        },
    },
    "Al3+": {
        "name": "Aluminium",
        "q": 3,
        "sym": "Al",
        "poly": False,
        "col": "#FFFFFF",
        "app": "White crystalline solid",
        "flame": ("#2563EB", "No characteristic flame color."),
        "tests": {
            "group3_nh4oh": {
                "obs": (
                    "White gelatinous precipitate formed in Group III"
                    " medium."
                ),
                "liq": "#F1F5F9",
                "ppt": "#E2E8F0",
                "gas": None,
            },
            "lake_test": {
                "obs": (
                    "Blue precipitate (lake) suspended in a colorless"
                    " solution."
                ),
                "liq": "#F8FAFC",
                "ppt": None,
                "gas": "blue_lake",
            },
            "naoh_cation": {
                "obs": (
                    "White gelatinous precipitate formed, soluble in excess"
                    " NaOH."
                ),
                "liq": "#F1F5F9",
                "ppt": "#E2E8F0",
                "gas": None,
            },
        },
    },
    "Zn2+": {
        "name": "Zinc",
        "q": 2,
        "sym": "Zn",
        "poly": False,
        "col": "#FFFFFF",
        "app": "White solid / amorphous powder",
        "flame": ("#10B981", "Faint green flashes observed on strong heating."),
        "tests": {
            "group4_h2s": {
                "obs": (
                    "Dirty white precipitate formed in ammoniacal Group IV"
                    " medium."
                ),
                "liq": "#E2E8F0",
                "ppt": "#CBD5E1",
                "gas": None,
            },
            "naoh_cation": {
                "obs": (
                    "White gelatinous precipitate formed, soluble in excess"
                    " NaOH."
                ),
                "liq": "#F1F5F9",
                "ppt": "#FFFFFF",
                "gas": None,
            },
            "k4fecn6": {
                "obs": "Bluish-white precipitate formed.",
                "liq": "#DBEAFE",
                "ppt": "#93C5FD",
                "gas": None,
            },
        },
    },
    "Mn2+": {
        "name": "Manganese(II)",
        "q": 2,
        "sym": "Mn",
        "poly": False,
        "col": "#FCE7F3",
        "app": "Light pink crystalline solid",
        "flame": ("#2563EB", "No characteristic flame color."),
        "tests": {
            "group4_h2s": {
                "obs": (
                    "Buff (flesh-colored) precipitate formed in ammoniacal"
                    " Group IV medium."
                ),
                "liq": "#FFEDD5",
                "ppt": "#FDBA74",
                "gas": None,
            },
            "naoh_cation": {
                "obs": (
                    "White precipitate formed which rapidly turns brown/black"
                    " on exposure to air."
                ),
                "liq": "#FEF3C7",
                "ppt": "#78350F",
                "gas": None,
            },
        },
    },
    "Ba2+": {
        "name": "Barium",
        "q": 2,
        "sym": "Ba",
        "poly": False,
        "col": "#FFFFFF",
        "app": "White crystalline solid",
        "flame": ("#84CC16", "Persistent apple-green flame observed."),
        "tests": {
            "group5_carb": {
                "obs": (
                    "White precipitate formed on adding Group V reagent"
                    " (NH4)2CO3."
                ),
                "liq": "#F8FAFC",
                "ppt": "#FFFFFF",
                "gas": None,
            },
            "k2cro4": {
                "obs": "Bright yellow precipitate formed.",
                "liq": "#FEF08A",
                "ppt": "#EAB308",
                "gas": None,
            },
        },
    },
    "Sr2+": {
        "name": "Strontium",
        "q": 2,
        "sym": "Sr",
        "poly": False,
        "col": "#FFFFFF",
        "app": "White crystalline solid",
        "flame": ("#DC2626", "Persistent crimson-red flame observed."),
        "tests": {
            "group5_carb": {
                "obs": (
                    "White precipitate formed on adding Group V reagent"
                    " (NH4)2CO3."
                ),
                "liq": "#F8FAFC",
                "ppt": "#FFFFFF",
                "gas": None,
            },
            "nh4_so4": {
                "obs": "White precipitate formed on warming.",
                "liq": "#F8FAFC",
                "ppt": "#FFFFFF",
                "gas": None,
            },
        },
    },
    "Ca2+": {
        "name": "Calcium",
        "q": 2,
        "sym": "Ca",
        "poly": False,
        "col": "#FFFFFF",
        "app": "White solid / powder",
        "flame": ("#EA580C", "Brick-red flame observed."),
        "tests": {
            "group5_carb": {
                "obs": (
                    "White precipitate formed on adding Group V reagent"
                    " (NH4)2CO3."
                ),
                "liq": "#F8FAFC",
                "ppt": "#FFFFFF",
                "gas": None,
            },
            "nh4_oxalate": {
                "obs": "White precipitate formed, insoluble in acetic acid.",
                "liq": "#F8FAFC",
                "ppt": "#FFFFFF",
                "gas": None,
            },
        },
    },
    "Mg2+": {
        "name": "Magnesium",
        "q": 2,
        "sym": "Mg",
        "poly": False,
        "col": "#FFFFFF",
        "app": "White crystalline solid",
        "flame": ("#2563EB", "No characteristic flame color."),
        "tests": {
            "group6_phosphate": {
                "obs": (
                    "White crystalline precipitate formed on scratching inner"
                    " walls of test tube."
                ),
                "liq": "#F8FAFC",
                "ppt": "#FFFFFF",
                "gas": None,
            }
        },
    },
}


ANIONS = {
    "CO3^2-": {
        "name": "Carbonate",
        "q": 2,
        "sym": "CO3",
        "poly": True,
        "tests": {
            "dil_h2so4": {
                "obs": (
                    "Brisk effervescence with evolution of a colorless,"
                    " odorless gas."
                ),
                "liq": "#E0F2FE",
                "ppt": None,
                "gas": "bubbles",
            },
            "conc_h2so4": {
                "obs": (
                    "Brisk effervescence with evolution of a colorless,"
                    " odorless gas."
                ),
                "liq": "#E0F2FE",
                "ppt": None,
                "gas": "bubbles",
            },
            "lime_water": {
                "obs": (
                    "Evolved gas turns lime water milky; milkiness disappears"
                    " on passing excess gas."
                ),
                "liq": "#F8FAFC",
                "ppt": "#FFFFFF",
                "gas": None,
            },
        },
    },
    "CH3COO-": {
        "name": "Acetate",
        "q": 1,
        "sym": "CH3COO",
        "poly": True,
        "tests": {
            "dil_h2so4": {
                "obs": (
                    "Colorless vapors with characteristic smell of vinegar"
                    " evolved on warming."
                ),
                "liq": "#E0F2FE",
                "ppt": None,
                "gas": "white_fumes",
            },
            "conc_h2so4": {
                "obs": (
                    "Strong smell of vinegar evolved on warming with"
                    " concentrated acid."
                ),
                "liq": "#E0F2FE",
                "ppt": None,
                "gas": "white_fumes",
            },
            "ester_test": {
                "obs": "Pleasant fruity smell evolved on warming.",
                "liq": "#FEF9C3",
                "ppt": None,
                "gas": "fruity",
            },
            "fecl3_acetate": {
                "obs": (
                    "Deep reddish-brown coloration / precipitate formed on"
                    " adding neutral FeCl3."
                ),
                "liq": "#991B1B",
                "ppt": "#7F1D1D",
                "gas": None,
            },
        },
    },
    "Cl-": {
        "name": "Chloride",
        "q": 1,
        "sym": "Cl",
        "poly": False,
        "tests": {
            "conc_h2so4": {
                "obs": (
                    "Colorless gas with pungent smell evolved; gives dense"
                    " white fumes with a glass rod dipped in NH4OH."
                ),
                "liq": "#E0F2FE",
                "ppt": None,
                "gas": "white_fumes",
            },
            "agno3": {
                "obs": (
                    "Curdy white precipitate formed, completely soluble in"
                    " excess NH4OH."
                ),
                "liq": "#F8FAFC",
                "ppt": "#FFFFFF",
                "gas": None,
            },
        },
    },
    "Br-": {
        "name": "Bromide",
        "q": 1,
        "sym": "Br",
        "poly": False,
        "tests": {
            "conc_h2so4": {
                "obs": (
                    "Reddish-brown vapors with pungent smell evolved; vapors"
                    " intensify on adding MnO2."
                ),
                "liq": "#FFEDD5",
                "ppt": None,
                "gas": "brown_gas",
            },
            "agno3": {
                "obs": (
                    "Pale yellow precipitate formed, sparingly soluble in"
                    " excess NH4OH."
                ),
                "liq": "#FEFCE8",
                "ppt": "#FEF08A",
                "gas": None,
            },
        },
    },
    "NO3-": {
        "name": "Nitrate",
        "q": 1,
        "sym": "NO3",
        "poly": True,
        "tests": {
            "conc_h2so4": {
                "obs": (
                    "Reddish-brown pungent fumes evolved; fumes intensify on"
                    " heating with copper turnings."
                ),
                "liq": "#FEF2F2",
                "ppt": None,
                "gas": "brown_gas",
            },
            "brown_ring": {
                "obs": (
                    "Dark brown ring formed at the junction of the two liquid"
                    " layers."
                ),
                "liq": "#E0F2FE",
                "ppt": None,
                "gas": "brown_ring",
            },
        },
    },
    "SO4^2-": {
        "name": "Sulphate",
        "q": 2,
        "sym": "SO4",
        "poly": True,
        "tests": {
            "bacl2": {
                "obs": (
                    "Thick white precipitate formed, completely insoluble in"
                    " concentrated HCl."
                ),
                "liq": "#F1F5F9",
                "ppt": "#FFFFFF",
                "gas": None,
            }
        },
    },
}

INVALID_PAIRS = {("Al3+", "CO3^2-"), ("NH4+", "CO3^2-")}


def generate_random_salt():
    while True:
        cat_key = random.choice(list(CATIONS.keys()))
        an_key = random.choice(list(ANIONS.keys()))
        if (cat_key, an_key) not in INVALID_PAIRS:
            break
    c, a = CATIONS[cat_key], ANIONS[an_key]
    g = math.gcd(c["q"], a["q"])
    c_sub, a_sub = a["q"] // g, c["q"] // g
    c_str = (
        f"({c['sym']}){c_sub}"
        if (c["poly"] and c_sub > 1)
        else (f"{c['sym']}{c_sub}" if c_sub > 1 else c["sym"])
    )
    a_str = (
        f"({a['sym']}){a_sub}"
        if (a["poly"] and a_sub > 1)
        else (f"{a['sym']}{a_sub}" if a_sub > 1 else a["sym"])
    )
    merged_tests = {**c["tests"], **a["tests"]}
    return {
        "formula": f"{c_str}{a_str}",
        "name": f"{c['name']} {a['name']}",
        "cation": cat_key,
        "anion": an_key,
        "salt_color": c["col"],
        "appearance": c["app"],
        "flame": c["flame"],
        "tests": merged_tests,
    }


def render_test_tube_svg(
    liquid_color="#E0F2FE", ppt_color=None, effect=None, label="Test Tube"
):
    ppt_svg = ""
    if ppt_color:
        ppt_svg = (
            f'<path d="M 62 190 Q 62 228 100 228 Q 138 228 138 190 Z"'
            f' fill="{ppt_color}" stroke="#94A3B8" stroke-width="1"/>'
        )
    effect_svg = ""
    if effect == "bubbles":
        effect_svg = (
            '<circle cx="85" cy="175" r="4" fill="none" stroke="#FFFFFF"'
            ' stroke-width="2"/><circle cx="105" cy="155" r="5" fill="none"'
            ' stroke="#FFFFFF" stroke-width="2"/><text x="100" y="25"'
            ' font-size="12" fill="#475569" text-anchor="middle">Brisk'
            " Effervescence</text>"
        )
    elif effect == "white_fumes":
        effect_svg = (
            '<ellipse cx="100" cy="50" rx="28" ry="12" fill="#E2E8F0"'
            ' opacity="0.8"/><text x="100" y="15" font-size="12" fill="#475569"'
            ' text-anchor="middle">Colorless / White Vapors</text>'
        )
    elif effect == "ammonia":
        effect_svg = (
            '<rect x="88" y="12" width="24" height="35" rx="3"'
            ' fill="#2563EB"/><text x="100" y="60" font-size="11"'
            ' fill="#1E40AF" text-anchor="middle">Red Litmus to Blue</text>'
        )
    elif effect == "brown_gas":
        effect_svg = (
            '<rect x="64" y="65" width="72" height="55" fill="#9A3412"'
            ' opacity="0.45"/><text x="100" y="20" font-size="12"'
            ' fill="#7C2D12" text-anchor="middle">Reddish-Brown Vapors</text>'
        )
    elif effect == "brown_ring":
        effect_svg = (
            '<rect x="63" y="155" width="74" height="10"'
            ' fill="#451A03"/><text x="100" y="148" font-size="11"'
            ' fill="#451A03" font-weight="bold" text-anchor="middle">Dark Brown'
            " Ring</text>"
        )
    elif effect == "fruity":
        effect_svg = (
            '<text x="100" y="30" font-size="13" fill="#B45309"'
            ' text-anchor="middle">Fruity Vapors</text>'
        )
    elif effect == "blue_lake":
        effect_svg = (
            '<ellipse cx="92" cy="145" rx="18" ry="8"'
            ' fill="#2563EB"/><ellipse cx="110" cy="158" rx="14" ry="6"'
            ' fill="#1D4ED8"/><text x="100" y="25" font-size="12"'
            ' fill="#1E40AF" font-weight="bold" text-anchor="middle">Floating'
            " Blue Lake</text>"
        )
    return (
        '<div style="display:flex; flex-direction:column; align-items:center;'
        " background:#F8FAFC; padding:12px; border-radius:12px; border:1px"
        ' solid #E2E8F0;"><svg width="200" height="250" viewBox="0 0 200'
        ' 250"><path d="M 62 120 L 62 190 Q 62 228 100 228 Q 138 228 138 190'
        f' L 138 120 Z" fill="{liquid_color}"/>{ppt_svg}{effect_svg}<path'
        ' d="M 52 55 L 62 65 L 62 190 Q 62 228 100 228 Q 138 228 138 190 L 138'
        ' 65 L 148 55" fill="none" stroke="#64748B"'
        ' stroke-width="4"/></svg><span style="font-weight:600;'
        f' color:#334155; font-size:14px;">{label}</span></div>'
    )


def render_flame_svg(flame_color, description):
    return (
        '<div style="display:flex; flex-direction:column; align-items:center;'
        ' background:#0F172A; padding:14px; border-radius:12px;"><svg'
        ' width="200" height="230" viewBox="0 0 200 230"><path d="M 100 145 Q'
        f' 72 110 100 35 Q 128 110 100 145 Z" fill="{flame_color}"/><line'
        ' x1="20" y1="115" x2="95" y2="115" stroke="#94A3B8"'
        ' stroke-width="3"/><circle cx="100" cy="115" r="5" fill="none"'
        ' stroke="#E2E8F0" stroke-width="2.5"/><rect x="88" y="145" width="24"'
        ' height="65" fill="#64748B"/><rect x="65" y="210" width="70"'
        ' height="12" rx="4" fill="#475569"/></svg><span'
        ' style="color:#F8FAFC; font-size:13px;'
        f' text-align:center;">{description}</span></div>'
    )


st.set_page_config(page_title="Visual CBSE Salt Analysis Lab", layout="wide")

if "salt" not in st.session_state:
    st.session_state.salt = generate_random_salt()
    st.session_state.log = []
    st.session_state.visual = render_test_tube_svg(
        "#F1F5F9",
        st.session_state.salt["salt_color"],
        None,
        "Unknown Salt Sample",
    )
    st.session_state.current_obs = (
        f"Physical Appearance: {st.session_state.salt['appearance']}"
    )

salt = st.session_state.salt

st.title("Visual Chemistry Lab: CBSE Class 11 Salt Analysis")
st.caption(
    "Syllabus Ions: CO3^2-, CH3COO-, Cl-, Br-, NO3-, SO4^2- | NH4+, Al3+, Zn2+,"
    " Mn2+, Ba2+, Sr2+, Ca2+, Mg2+"
)

left_col, mid_col, right_col = st.columns([1.4, 1.1, 1.1])

with left_col:
    st.subheader("1. Lab Bench & Reagents")
    tab1, tab2, tab3 = st.tabs(["Dry Tests", "Anion Tests", "Cation Groups"])
    with tab1:
        if st.button("Perform Platinum Wire Flame Test", use_container_width=True):
            f_color, f_desc = salt["flame"]
            st.session_state.visual = render_flame_svg(f_color, f_desc)
            st.session_state.current_obs = f"**Flame Test:** {f_desc}"
            st.session_state.log.append(st.session_state.current_obs)
    with tab2:
        anion_choice = st.selectbox(
            "Select Anion Reagent:",
            [
                "Dilute H2SO4",
                "Pass Evolved Gas through Lime Water",
                "Concentrated H2SO4 + Heat",
                "Esterification Test (Ethanol + Conc. H2SO4 + Heat)",
                "Neutral Ferric Chloride (FeCl3) Solution",
                "Silver Nitrate (AgNO3) Solution",
                "Brown Ring Test (Fresh FeSO4 + Conc. H2SO4)",
                "Barium Chloride (BaCl2) Solution",
            ],
        )
        if st.button("Run Anion Test", use_container_width=True):
            key_map = {
                "Dilute H2SO4": "dil_h2so4",
                "Pass Evolved Gas through Lime Water": "lime_water",
                "Concentrated H2SO4 + Heat": "conc_h2so4",
                "Esterification Test (Ethanol + Conc. H2SO4 + Heat)": (
                    "ester_test"
                ),
                "Neutral Ferric Chloride (FeCl3) Solution": "fecl3_acetate",
                "Silver Nitrate (AgNO3) Solution": "agno3",
                "Brown Ring Test (Fresh FeSO4 + Conc. H2SO4)": "brown_ring",
                "Barium Chloride (BaCl2) Solution": "bacl2",
            }
            res = salt["tests"].get(
                key_map[anion_choice],
                {
                    "obs": "No characteristic reaction / Clear solution.",
                    "liq": "#E0F2FE",
                    "ppt": None,
                    "gas": None,
                },
            )
            st.session_state.visual = render_test_tube_svg(
                res["liq"], res["ppt"], res["gas"], anion_choice
            )
            st.session_state.current_obs = (
                f"**{anion_choice}:** {res['obs']}"
            )
            st.session_state.log.append(st.session_state.current_obs)
    with tab3:
        cation_choice = st.selectbox(
            "Select Cation Group / Confirmatory Reagent:",
            [
                "Group 0: NaOH Solution + Heat",
                "Group 0 Confirmatory: Nessler's Reagent",
                "Group III: Solid NH4Cl + Excess NH4OH",
                "Group III Confirmatory: Blue Litmus + NH4OH (Lake Test)",
                "Group IV: Pass H2S Gas in Ammoniacal Medium",
                "Group III / IV Confirmatory: NaOH Solution (Dropwise & Excess)",
                "Group IV Confirmatory: Potassium Ferrocyanide K4[Fe(CN)6]",
                "Group V: (NH4)2CO3 in presence of NH4Cl & NH4OH",
                "Group V Confirmatory: Potassium Chromate (K2CrO4)",
                "Group V Confirmatory: Ammonium Sulphate (NH4)2SO4 + Heat",
                "Group V Confirmatory: Ammonium Oxalate Solution",
                "Group VI: Disodium Hydrogen Phosphate + NH4OH + Scratching",
            ],
        )
        if st.button("Run Cation Test", use_container_width=True):
            c_map = {
                "Group 0: NaOH Solution + Heat": "naoh_heat",
                "Group 0 Confirmatory: Nessler's Reagent": "nessler",
                "Group III: Solid NH4Cl + Excess NH4OH": "group3_nh4oh",
                "Group III Confirmatory: Blue Litmus + NH4OH (Lake Test)": (
                    "lake_test"
                ),
                "Group IV: Pass H2S Gas in Ammoniacal Medium": "group4_h2s",
                "Group III / IV Confirmatory: NaOH Solution (Dropwise & Excess)": (
                    "naoh_cation"
                ),
                "Group IV Confirmatory: Potassium Ferrocyanide K4[Fe(CN)6]": (
                    "k4fecn6"
                ),
                "Group V: (NH4)2CO3 in presence of NH4Cl & NH4OH": (
                    "group5_carb"
                ),
                "Group V Confirmatory: Potassium Chromate (K2CrO4)": "k2cro4",
                "Group V Confirmatory: Ammonium Sulphate (NH4)2SO4 + Heat": (
                    "nh4_so4"
                ),
                "Group V Confirmatory: Ammonium Oxalate Solution": (
                    "nh4_oxalate"
                ),
                "Group VI: Disodium Hydrogen Phosphate + NH4OH + Scratching": (
                    "group6_phosphate"
                ),
            }
            res = salt["tests"].get(
                c_map[cation_choice],
                {
                    "obs": "No precipitate formed (Proceed to next group).",
                    "liq": "#E0F2FE",
                    "ppt": None,
                    "gas": None,
                },
            )
            st.session_state.visual = render_test_tube_svg(
                res["liq"], res["ppt"], res["gas"], cation_choice
            )
            st.session_state.current_obs = (
                f"**{cation_choice}:** {res['obs']}"
            )
            st.session_state.log.append(st.session_state.current_obs)
    st.info(st.session_state.current_obs)

with mid_col:
    st.subheader("2. Live Apparatus View")
    st.markdown(st.session_state.visual, unsafe_allow_html=True)

with right_col:
    st.subheader("3. Identify Unknown Salt")
    user_cat = st.selectbox(
        "Select Cation:",
        [
            "Select...",
            "NH4+",
            "Al3+",
            "Zn2+",
            "Mn2+",
            "Ba2+",
            "Sr2+",
            "Ca2+",
            "Mg2+",
        ],
    )
    user_an = st.selectbox(
        "Select Anion:",
        ["Select...", "CO3^2-", "CH3COO-", "Cl-", "Br-", "NO3-", "SO4^2-"],
    )
    if st.button("Submit Final Report", type="primary", use_container_width=True):
        if user_cat == salt["cation"] and user_an == salt["anion"]:
            st.balloons()
            st.success(
                f"**Correct!** Unknown salt is **{salt['name']}"
                f" ({salt['formula']})**."
            )
        else:
            st.error("Incorrect identification. Check your lab notebook!")
    if st.button("New Unknown Salt", use_container_width=True):
        st.session_state.salt = generate_random_salt()
        st.session_state.log = []
        st.session_state.visual = render_test_tube_svg(
            "#F1F5F9",
            st.session_state.salt["salt_color"],
            None,
            "Unknown Salt Sample",
        )
        st.session_state.current_obs = (
            f"Physical Appearance: {st.session_state.salt['appearance']}"
        )
        st.rerun()

if st.session_state.log:
    st.divider()
    st.subheader("Recorded Observations")
    for idx, entry in enumerate(st.session_state.log, 1):
        st.markdown(f"{idx}. {entry}")
