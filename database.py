# ==============================================================================
# CONFIGURAZIONE GLOBALE FINITURE
# ==============================================================================
FINITURE_CONFIG = {
    # Metalli
    "VERNICIABILE": ("", ""),
    "ZINCATO": ("ZN", "ZINC"),
    "INOX": ("INOX", "INOX"),
    "INOX S/B": ("INOX S/B", "INOX S/B"),
    "INOX TELA DI LINO": ("INOX T/L", "INOX TELA DI LINO"),
    "ALLUMINIO": ("ALL", "ALLUMINIO"),
    
    # Legno e derivati
    "LAMINATO": ("LAM", "LAMINATO"),
    "NOBILITATO": ("NOB", "NOBILITATO"),
    "TRUCIOLARE": ("TRUC", "TRUCIOLARE"),
    "OSB": ("OSB", "OSB"),
    "HPL": ("HPL", "HPL"),
    
    # Plastiche e polimeri
    "PLX": ("PLX", "PLEXIGLASS"),
    "POLICARBONATO": ("POL/CARB", "POLICARBONATO"),
    "PVC": ("PVC", "PVC"),
    "GOMMA": ("GOMMA", "GOMMA"),
    
    # Vetri
    "VETRO TEMPERATO": ("VETR.TEMP", "VETRO TEMPRATO"),
    "VETRO SATINATO": ("VETR.SAT", "VETRO SATINATO")
}

OPZIONI_COMPATIBILITA = ["", "F25", "F25 BESPOKE", "F50", "F50 BESPOKE", "UNIVERSAL", "BC", "FORTISSIMO", "MINIRACK", "UNIMOB", "STAND-ALONE"]

# ==============================================================================
# REGOLE AUTOMATICHE: ASSOCIAZIONE FINITURE -> PILLS OBBLIGATORI
# ==============================================================================
FINITURE_AUTO_PILLS = {
    # Gruppo 1: Materiali a base legno / pannelli
    ("LAMINATO", "NOBILITATO", "TRUCIOLATO", "OSB", "HPL"): [
        ("Bordi smussati", 10),
        ("Con lati bordati", 11),
        ("Fresata", 12),
        ("Fresato", 13),
        ("Lato della fresatura (+)", 14)
    ],
    # Gruppo 2: Materiali plastici e vetri
    ("PLX", "POLICARBONATO", "VETRO TEMPRATO", "VETRO SATINATO"): [
        ("Antiurto", 10),
        ("Con lati bordati", 11),
        ("Con logo", 12),
        ("Rasterizzato", 13),
        ("Rasterizzata", 14)
    ]
}
# ==============================================================================
# DATABASE ARTICOLI: SALES PART
# ==============================================================================
SALES_PART_ARTICOLI = {
    "Adattatore": {
        "part_type": "SALES PART",
        "output_tech": "ADATT",
        "output_comm": "ADATTATORE",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": [
            ("Compatibilità piede di base (+)", 5),
            ("Con componente saldato", 51),
            ("Con inserti filettati", 52),
            ("Con viteria", 53),
            ("Forato", 2),
            ("Liscio", 3),
            ("Orientamento Destro / Sinistro (+)", 1),
            ("Predisposto per montante (+)", 54),
            ("Per ripiano di base", 55),
            ("Per ripiano di legno", 56),
            ("Per ripiano di vetro", 57),
            ("Piegato", 58),
            ("Regolabile", 4)
        ]
    },
    "Anta": {
        "part_type": "SALES PART",
        "output_tech": "ANT",
        "output_comm": "ANTA",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "A BATTENTE": ("BATT", "A BATTENTE"),
            "SCORREVOLE": ("SCORR", "SCORREVOLE"),
            "PER CANCELLETTO": ("CANC", "PER CANCELLETTO")
        },
        "disabled_dims": ["Ø"],
        "pills_config": [
            ("Orientamento Destro / Sinistro (+)", 1),
            ("Con foro serratura", 3),
            ("Con serratura", 51),
            ("Forata", 2),
            ("Con viteria", 52)
        ]
    },
    "Canalina passa cavi": {
        "part_type": "SALES PART",
        "output_tech": "CAN P.CAVI",
        "output_comm": "CANALINA PASSA CAVI",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": [
            ("Forata", 1)
        ]
    },
    "Cesto in filo": {
        "part_type": "SALES PART",
        "output_tech": "CEST FIL",
        "output_comm": "CESTO IN FILO",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": [],
        "pills_config": []
    },
    "Chiusura": {
        "part_type": "SALES PART",
        "output_tech": "CHIUS",
        "output_comm": "CHIUSURA",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "FRONTALE": ("FRONT", "FRONTALE"),
            "SUPERIORE": ("SUP", "SUPERIORE"),
            "INFERIORE": ("INF", "INFERIORE")
        },
        "disabled_dims": ["Ø"],
        "pills_config": [
            ("Per ripiano di base", 1)
        ]
    },
    "Cielino": {
        "part_type": "SALES PART",
        "output_tech": "CIEL",
        "output_comm": "CIELINO",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "DRITTO": ("DRT", "DRITTO"),
            "PER VETRINA": ("X VTR", "PER VETRINA")
        },
        "disabled_dims": ["Ø"],
        "pills_config": [
            ("Con viteria", 52),
            ("Stondato", 1),
            ("Con illuminazione", 51)
        ]
    },
    "Compensazione": {
        "part_type": "SALES PART",
        "output_tech": "COMP",
        "output_comm": "COMPENSAZIONE",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Coprimontante": {
        "part_type": "SALES PART",
        "output_tech": "COPR MONT",
        "output_comm": "COPRIMONTANTE",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "PER MONTANTE 30X30": ("XM30X30", "XM30X30"),
            "PER MONTANTE 70X30": ("XM70X30", "XM70X30"),
            "PER MONTANTE 90X30": ("XM90X30", "XM90X30"),
            "PER MONTANTE L55": ("XML55", "XML55"),
            "PER MONTANTE L80": ("XML80", "XML80"),
            "PER MONTANTE L100/120": ("XML100/120", "XML100/120")
        },
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Copripiede": {
        "part_type": "SALES PART",
        "output_tech": "COPR PIED",
        "output_comm": "COPRIPIEDE",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "PER PIEDE H90": ("XPH90", "XPH90"),
            "PER PIEDE H100": ("XPH100", "XPH100"),
            "PER PIEDE H150": ("XPH150", "XPH150"),
        },
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Coprischienale": {
        "part_type": "SALES PART",
        "output_tech": "COPR SCHIEN",
        "output_comm": "COPRISCHIENALE",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Corrente": {
        "part_type": "SALES PART",
        "output_tech": "CORR",
        "output_comm": "CORRENTE",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "VPA": ("VPA", "VPA"),
            "TUBOLARE": ("TUB", "TUBOLARE"),
            "ESPOSITIVO": ("ESP", "ESPOSITIVO"),
            "A SEGGIOLA": ("SEG", "A SEGGIOLA")
        },
        "disabled_dims": ["Ø", "P"],
        "pills_config": []
    },
    "Diagonale": {
        "part_type": "SALES PART",
        "output_tech": "DIAG",
        "output_comm": "DIAGONALE",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø", "P"],
        "pills_config": []
    },
    "Distanziale": {
        "part_type": "SALES PART",
        "output_tech": "DIST",
        "output_comm": "DISTANZIALE",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Divisorio": {
        "part_type": "SALES PART",
        "output_tech": "DIV",
        "output_comm": "DIVISORIO",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "STANDARD": ("", ""),
            "IN FILO": ("FIL", "IN FILO")
        },
        "disabled_dims": [],
        "pills_config": []
    },
    "Fascia": {
        "part_type": "SALES PART",
        "output_tech": "FASCIA",
        "output_comm": "FASCIA",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "PER BANCO COMPONIBILE": ("X BANC COMP", "PER BACNCO COMPONIBILE"),
            "PER BASE MOBILE": ("X BAS MOB", "PER BASE MOBILE")
        },
        "disabled_dims": ["Ø"],
        "pills_config": [
            ("Con scasso", 1)
        ]
    },
    "Fiancata laterale": {
        "part_type": "SALES PART",
        "output_tech": "FIANC",
        "output_comm": "FIANCATA LATERALE",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "ESTERNA": ("EST", "ESTERNA"),
            "INTERNA": ("INT", "INTERNA"),
            "SCATOLATA": ("SCAT", "SCATOLATA")
        },
        "disabled_dims": ["Ø", "P"],
        "pills_config": [
            ("Orientamento Destro / Sinistro (+)", 1),
            ("Per testata scatolata", 51),
            ("Con omega di rinforzo", 52),
            ("Compatibilità piede di base (+)", 2),
            ("Con viteria", 52)
        ]
    },
    "Fianco": {
        "part_type": "SALES PART",
        "output_tech": "FIANC",
        "output_comm": "FIANCO",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Filo": {
        "part_type": "SALES PART",
        "output_tech": "FIL",
        "output_comm": "FILO",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["P", "H"],
        "pills_config": []
    },
    "Frontalino": {
        "part_type": "SALES PART",
        "output_tech": "FRONT",
        "output_comm": "FRONTALINO",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "STANDARD": ("", ""),
            "IN FILO": ("FIL", "IN FILO")
        },
        "disabled_dims": [],
        "pills_config": []
    },
    "Frontale": {
        "part_type": "SALES PART",
        "output_tech": "FRONT",
        "output_comm": "FRONTALE",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "STANDARD": ("", ""),
            "IN FILO": ("FIL", "IN FILO")
        },
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Gancio": {
        "part_type": "SALES PART",
        "output_tech": "GANC",
        "output_comm": "GANCIO",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": [],
        "pills_config": []
    },
    "Mensola": {
        "part_type": "SALES PART",
        "output_tech": "MENS",
        "output_comm": "MENSOLA",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø", "L"],
        "pills_config": []
    },
    "Montante": {
        "part_type": "SALES PART",
        "output_tech": "MONT",
        "output_comm": "MONTANTE",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "DECORATIVO 30X30": ("DEC 30X30", "DECORATIVO 30X30"),
            "TUBOLARE 30X30": ("TUB30X30", "TUBOLARE 30X30"),
            "SEZIONE 70X30": ("70X30", "SEZIONE 70X30"),
            "SEZIONE 90X30": ("90X30", "SEZIONE 90X30"),
            "SEZIONE L55": ("L55", "SEZIONE L55"),
            "SEZIONE L80": ("L80", "SEZIONE L80"),
            "SEZIONE L100": ("L100", "SEZIONE L100"),
            "SEZIONE L120": ("L120", "SEZIONE L120")
        },
        "disabled_dims": ["Ø", "L"],
        "pills_config": [
            ("Asolato", 2),
            ("Biasolato", 3),
            ("Con mensole", 5),
            ("Con mensole saldate", 6),
            ("Con viteria", 51),
            ("Orientamento Destro / Sinistro (+)", 1),
            ("Compatibilità piede di base (+)", 4)
        ]
    },
    "Pannello": {
        "part_type": "SALES PART",
        "output_tech": "PANN",
        "output_comm": "PANNELLO",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø", "P"],
        "pills_config": []
    },
    "Pannello di rivestimento": {
        "part_type": "SALES PART",
        "output_tech": "PANN RIV",
        "output_comm": "PANNELLO RIVESTIMENTO",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "AVANZATO": ("AV", "AVANZATO"),
            "POSTERIORE": ("POST", "POSTERIORE")
        },
        "disabled_dims": ["P", "Ø"],
        "pills_config": [
            ("Antisgancio", 6),
            ("Attacco montante", 5),
            ("Con componente saldato", 7),
            ("Con viteria", 51),
            ("Forato", 4),
            ("Liscio", 3),
            ("Orientamento Destro / Sinistro (+)", 1),
            ("Predisposto per montante (+)", 8),
            ("Con finestra", 9),
            ("Angolo aperto", 10),
            ("Angolo chiuso", 11),
            ("Con scasso", 12),
            ("Scantonato", 2),
            ("Con mensole", 13)
        ]
    },
    "Pannello frontale": {
        "part_type": "SALES PART",
        "output_tech": "PANN FRONT",
        "output_comm": "PANNELLO FRONTALE",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø", "P"],
        "pills_config": []
    },
    "Pedana di base": {
        "part_type": "SALES PART",
        "output_tech": "PED BAS",
        "output_comm": "PEDANA DI BASE",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Piastra di fissaggio": {
        "part_type": "SALES PART",
        "output_tech": "PIAST",
        "output_comm": "PIASTRA FISSAGGIO",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Piede di base": {
        "part_type": "SALES PART",
        "output_tech": "PIED BAS",
        "output_comm": "PIEDE DI BASE",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "H90": ("H90", "H90"),
            "H100": ("H100", "H100"),
            "H150": ("H150", "H150")
        },
        "disabled_dims": ["Ø", "P", "H"],
        "pills_config": []
    },
    "Profilo/Angolare": {
        "part_type": "SALES PART",
        "output_tech": "PROF",
        "output_comm": "PROFILO",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "A L": ("L", "L"),
            "A U": ("U", "U"),
            "A J": ("J", "J")
        },
        "disabled_dims": [],
        "pills_config": [
            ("Per tamponamento", 51)
        ]
    },
    "Protezione": {
        "part_type": "SALES PART",
        "output_tech": "PROT",
        "output_comm": "PROTEZIONE",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Rinforzo": {
        "part_type": "SALES PART",
        "output_tech": "RINF",
        "output_comm": "RINFORZO",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Ripiano": {
        "part_type": "SALES PART",
        "output_tech": "RIP",
        "output_comm": "RIPIANO",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "DI BASE": ("BAS", "DI BASE"),
            "IN FILO": ("FIL", "IN FILO"),
            "TOP": ("TOP", "TOP")
        },
        "disabled_dims": ["Ø"],
        "pills_config": [
            ("Con componente saldato", 52),
            ("Con viteria", 51),
            ("Forato", 2),
            ("Liscio", 3),
            ("Orientamento Destro / Sinistro (+)", 1),
            ("Con scasso", 5),
            ("Scantonato", 4)
        ]
    },
    "Schienale": {
        "part_type": "SALES PART",
        "output_tech": "SCHIEN",
        "output_comm": "SCHIENALE",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Staffa": {
        "part_type": "SALES PART",
        "output_tech": "STAFF",
        "output_comm": "STAFFA",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Tamponamento": {
        "part_type": "SALES PART",
        "output_tech": "TAMP",
        "output_comm": "TAMPONAMENTO",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Tappo": {
        "part_type": "SALES PART",
        "output_tech": "TAPPO",
        "output_comm": "TAPPO",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": [],
        "pills_config": []
    },
    "Traversino": {
        "part_type": "SALES PART",
        "output_tech": "TRAV",
        "output_comm": "TRAVERSINO",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Tubolare": {
        "part_type": "SALES PART",
        "output_tech": "TUB",
        "output_comm": "TUBOLARE",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "SEZIONE CIRCOLARE": ("SEZ CIRC", "SEZIONE CIRCOLARE"),
            "SEZIONE RETTANGOLARE": ("SEZ RET", "SEZIONE RETTANGOLARE")
        },
        "disabled_dims": [],
        "pills_config": []
    },
    "Vasca": {
        "part_type": "SALES PART",
        "output_tech": "VASC",
        "output_comm": "VASCA",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Zoccolatura": {
        "part_type": "SALES PART",
        "output_tech": "ZOCC",
        "output_comm": "ZOCCOLATURA",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    }
}
# ==============================================================================
# DATABASE ARTICOLI: PACKAGE PART (Solo quelli specifici)
# ==============================================================================
PACKAGE_PART_SPECIFICI = {
    "Avancassa": {
        "part_type": "PACKAGE PART",
        "output_tech": "AVCASSA",
        "output_comm": "AVANCASSA",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Banco componibile": {
        "part_type": "PACKAGE PART",
        "output_tech": "BANCO COMP",
        "output_comm": "BANCO COMPONIBILE",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Banco espositore": {
        "part_type": "PACKAGE PART",
        "output_tech": "BANC ESP",
        "output_comm": "BANCO ESPOSITORE",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Base": {
        "part_type": "PACKAGE PART",
        "output_tech": "BASE",
        "output_comm": "BASE",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "MOBILE": ("MOB", "MOBILE"),
            "FISSA MONOFRONTE": ("FISS MONOFRONT", "FISSA MONOFRONTE"),
            "FISSA BIFRONTE": ("FISS BIFRONT", "FISSA BIFRONTE")
        },
        "disabled_dims": ["Ø"],
        "pills_config": [
            ("Numero luci (+)", 1),
            ("Numero carrelli (+)", 2),
            ("Con viteria", 51)
            ]
    },
    "Cancelletto": {
        "part_type": "PACKAGE PART",
        "output_tech": "CANC",
        "output_comm": "CANCELLETTO",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": [],
        "pills_config": []
    },
    "Cassa pagamento automatico": {
        "part_type": "PACKAGE PART",
        "output_tech": "CASS PAG AUTO",
        "output_comm": "CASSA PAGAMENTO AUTOMATICO",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Cassetto estraibile": {
        "part_type": "PACKAGE PART",
        "output_tech": "CASS ESTR",
        "output_comm": "CASSETTO ESTRAIBILE",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Cassettiera": {
        "part_type": "PACKAGE PART",
        "output_tech": "CASSETTIERA",
        "output_comm": "CASSETTIERA",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Controventatura": {
        "part_type": "PACKAGE PART",
        "output_tech": "CT60",
        "output_comm": "CONTROVENTATURA",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "MURALE": ("M", "MURALE"),
            "GONDOLA": ("G", "GONDOLA")
        },
        "disabled_dims": ["Ø"],
        "pills_config": [
            ("Numero diagonali (+)", 1),
            ("Con distanziale (+)", 51),
            ("Predisposto per montante (+)", 2)
        ]
    },
    "Espositore": {
        "part_type": "PACKAGE PART",
        "output_tech": "ESP",
        "output_comm": "ESPOSITORE",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Espositore a gradoni": {
        "part_type": "PACKAGE PART",
        "output_tech": "ESPOSITORE_GRADONI",
        "output_comm": "ESPOSITORE A GRADONI",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Espositore riviste": {
        "part_type": "PACKAGE PART",
        "output_tech": "ESPOSITORE_RIVISTE",
        "output_comm": "ESPOSITORE RIVISTE",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
     "Mobile retrocassa": {
        "part_type": "PACKAGE PART",
        "output_tech": "MOB RETR CASS",
        "output_comm": "MOBILE RETROCASSA",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": [
             ("Con viteria", 51),
             ("Con accessori", 52),
             ("Con ripiani", 2),
             ("Con ante scorrevoli", 3),
             ("Mobile", 1) 
             ]
    },
    "Spalla": {
        "part_type": "PACKAGE PART",
        "output_tech": "SPALL",
        "output_comm": "SPALLA",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "L55": ("L55", "SEZIONE L55"),
            "L80 Z/M": ("L80 Z/M", "SEZIONE L80 Z/M"),
            "L80 Z/S": ("L80 Z/S", "SEZIONE L80 Z/S"),
            "L100 Z/M": ("L100 Z/M", "SEZIONE L100 Z/M"),
            "L100 Z/S": ("L100 Z/S", "SEZIONE L100 Z/S"),
            "L120 Z/S": ("L120 Z/S", "SEZIONE L120 Z/S")
        },
        "disabled_dims": ["Ø", "P"],
        "pills_config": [
             ("Antisismica", 2),
             ("Asimmetrica (+)", 51),
             ("Verniciata", 1),
             ("Diagonali doppie", 3),
             ("Diagonali incrociate", 4)
             ]
    },
    "Telaio saldato": {
        "part_type": "PACKAGE PART",
        "output_tech": "TEL SALD",
        "output_comm": "TELAIO SALDATO",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": [],
        "pills_config": []
    },
    "Totem": {
        "part_type": "PACKAGE PART",
        "output_tech": "TOTEM",
        "output_comm": "TOTEM",
        "ha_finitura": True,
        "ha_tipologia": False,
        "tipologie_config": {},
        "disabled_dims": ["Ø"],
        "pills_config": []
    },
    "Vetrina": {
        "part_type": "PACKAGE PART",
        "output_tech": "VETR",
        "output_comm": "VETRINA",
        "ha_finitura": True,
        "ha_tipologia": True,
        "tipologie_config": {
            "RETTA": ("RET", "RETTA"),
            "LVA": ("LVA", "LVA"),
            "DI TESTATA/SINGOLA": ("SING", "SINGOLA"),
            "PORSA": ("PORSA", "PORSA")
        },
        "disabled_dims": ["Ø"],
        "pills_config": [
            ("Compatibilità piede di base (+)", 2),
            ("Con accessori", 51),
            ("Con ante scorrevoli", 3),
            ("Con illuminazione", 1),
            ("Con serratura", 52)
        ]
    }
}
# ==============================================================================
# MASTER DATABASE UNIFICATO ARTICOLI
# ==============================================================================
DATABASE_ARTICOLI = {
    **SALES_PART_ARTICOLI,
    **PACKAGE_PART_SPECIFICI
}
# ==============================================================================
# DATABASE PILLS (SEMPLICI)
# ==============================================================================
DATABASE_PILLS = {
    "Angolo aperto": ("ANG AP", "ANGOLO APERTO"),
    "Angolo chiuso": ("ANG CHI", "ANGOLO CHIUSO"),
    "Antisgancio": ("ANT-SGANCIO", "ANTISGANCIO"),
    "Antisismica": ("ANT-SISM", "ANTISISMICA"),
    "Antiurto": ("ANT-URT", "ANTIURTO"),
    "Asolato": ("ASOL", "ASOLATO"),
    "Asolata": ("ASOL", "ASOLATA"),
    "Attacco a pinza": ("ATT PINZ", "ATTACCO A PINZA"),
    "Attacco a seggiola": ("ATT SEGG", "ATTACCO A SEGGIOLA"),
    "Attacco montante": ("ATT MONT", "ATTACCO MONTANTE"),
    "Biasolato": ("BI-ASOL", "BIASOLATO"),
    "Bordi smussati": ("B. SMUSS", "BORDI SMUSSATI"),
    "Completa di paracolpo ABS": ("CON PAR. ABS", "COMPLETA DI PARACOLPO ABS"),
    "Con ante scorrevoli": ("CON ANTE SCORR", "CON ANTE SCORREVOLI"),
    "Con accessori": ("+ACC", "CON ACCESSORI"),
    "Con batticarrello": ("CON BATT-CARRELLO", "CON BATTCARRELLO"),
    "Con bocchetta passacavi": ("CON BOCC P.CAVI", "CON BOCCHETTA PASSACAVI"),
    "Con collegamento superiore": ("CON COLL SUP", "CON COLLEGAMENTO SUPERIORE"),
    "Con compensazioni removibili": ("CON COMP REM", "CON COMPENSAZIONI REMOVIBILI"),
    "Con componente saldato": ("SALD", "CON COMPONENTE SALDATO"),
    "Con omega di rinforzo": ("+ OMEGA DI RINF", "CON OMEGA DI RINFORZO"),
    "Con finestra": ("CON FIN", "CON FINESTRA"),
    "Con foro serratura": ("CON FOR SERR", "CON FORO SERRATURA"),
    "Con guide RAM": ("+ G. RAM", "CON GUIDE RAM"),
    "Con illuminazione": ("CON ILLUM", "CON ILLUMINAZIONE"),
    "Con inserti filettati": ("+BOCC", "CON INSERTI FILETTATI"),
    "Con lati bordati": ("BORD", "CON LATI BORDATI"),
    "Con macchine di pagamento": ("CON MACCHINE DI PAGAMENTO", "CON MACCHINE DI PAGAMENTO"),
    "Con mensole": ("CON MENS", "CON MENSOLE"),
    "Con mensole saldate": ("CON MENS SALD", "CON MENSOLE SALDATE"),
    "Con portaprezzo": ("+PPRZ", "CON PORTAPREZZO"),
    "Con rinforzo": ("R", "CON RINFORZO/I"),
    "Con ripiani": ("CON RIP", "CON RIPIANI"),
    "Con ripiani inclinati": ("CON RIP INCL", "CON RIPIANI INCLINATI"),
    "Con ruote": ("+RUOTE", "CON RUOTE"),
    "Con scasso": ("SCASS", "CON SCASSO"),
    "Con scritta": ("CON SCRITTA", "CON SCRITTA"),
    "Con serratura": ("+SERR", "CON SERRATURA"),
    "Con viteria": ("+VIT", "CON VITERIA"),
    "Con viteria saldata": ("+VIT SALD", "CON VITERIA SALDATA"),
    "Diagonali doppie": ("DD", "DIAGONALI DOPPIE"),
    "Diagonali incrociate": ("CROC", "A CROCE"),
    "Dritto": ("DRITT", "DRITTO"),
    "Forato": ("FOR", "FORATO"),
    "Forata": ("FOR", "FORATA"),
    "Fresata": ("FRES", "FRESATA"),
    "Fresato": ("FRES", "FRESATO"),
    "Impilabile": ("IMP", "IMPILABILE"),
    "In filo": ("IN FILO", "IN FILO"),
    "In rete": ("IN RETE", "IN RETE"),
    "Inclinato": ("INCL", "INCLINATO"),
    "Inclinata": ("INCL", "INCLINATA"),
    "Liscio": ("LISC", "LISCIO"),
    "Liscia": ("LISC", "LISCIA"),
    "Mobile": ("MOB", "MOBILE"),
    "Nervata": ("NERV", "NERVATA"),
    "Per piani cottura": ("X PIANI COTT", "PER PIANI COTTURA"),
    "Per ripiano di base": ("X RIP BAS", "PER RIPIANO DI BASE"),
    "Per ripiano in legno": ("X RIP LEGNO", "PER RIPIANO IN LEGNO"),
    "Per ripiano in vetro": ("X RIP VETR", "PER RIPIANO IN VETRO"),
    "Per tamponamento": ("X TAMP", "PER TAMPONAMENTO"),
    "Per testata scatolata": ("X TEST SCAT", "PER TESTATA SCATOLATA"),
    "Piegato": ("PIEG", "PIEGATO"),
    "Piegata": ("PIEG", "PIEGATA"),
    "Portante": ("PORT", "PORTANTE"),
    "Predisposta per guida RAM": ("PRED G. RAM", "PREDISPOSTA PER GUIDA RAM"),
    "Profilo a L": ("PROF L", "PROFILO A L"),
    "Profilo a U": ("PROF U", "PROFILO A U"),
    "Rasterizzato": ("RAST", "RASTERIZZATO"),
    "Rasterizzata": ("RAST", "RASTERIZZATA"),
    "Regolabile": ("REG", "REGOLABILE"),
    "Rotante": ("ROTANTE", "ROT"),
    "Scantonato": ("SCANT", "SCANTONATO"),
    "Scantonata": ("SCANT", "SCANTONATA"),
    "Scorrevole": ("SCORR", "SCORREVOLE"),
    "Statico": ("STAT", "STATICO"),
    "Stondato": ("STOND", "STONDATO"),
    "Stondata": ("STOND", "STONDATA"),
    "Verniciato": ("VERN", "VERNICIATO"),
    "Verniciata": ("VERN", "VERNICIATA"),
    "Zincato": ("ZN", "ZINC"),
}
# ==============================================================================
# CONFIGURAZIONE SUB-OPTIONS / PILLS MULTISCELTA (+)
# ==============================================================================
SUB_OPTIONS_CONFIG = {
    "VPA (+)": {
        "Serie S": ("VPA S", "VPA S"),
        "Serie SS": ("VPA SS", "VPA SS"),
        "Serie M": ("VPA M", "VPA M"),
        "Serie L": ("VPA L", "VPA L")
    },
    "Numero luci (+)": {
        "1": ("1L", "1 LUCE"),
        "2": ("2L", "2 LUCI"),
        "3": ("3L", "3 LUCI"),
        "4": ("4L", "4 LUCI"),
        "5": ("5L", "5 LUCI"),
        "6": ("6L", "6 LUCI")
    },
    "Numero carrelli (+)": {
        "1": ("1C", "1 CARRELLO"),
        "2": ("2C", "2 CARRELLI"),
        "3": ("3C", "3 CARRELLI"),
        "4": ("4C", "4 CARRELLI"),
        "5": ("5C", "5 CARRELLI"),
        "6": ("6C", "6 CARRELLI")
    },
    "Con distanziale (+)": {
        "L100": ("S100", "S100"),
        "L150": ("S150", "S150"),
        "L200": ("S200", "S200"),
        "L250": ("S250", "S250")
    },
    "Numero diagonali (+)": {
        "Doppie": ("DD", "DIAGONALI DOPPIE"),
        "Triple": ("DT", "DIAGONALI TRIPLE"),
        "Quadruple": ("DQ", "DIAGONALI QUADRUPLE")
    },
    "Sezione montante (+)": {
        "L55": ("L55", "L55"),
        "L80 Z/S": ("L80 Z/S", "L80 Z/S"),
        "L80 Z/M": ("L80 Z/M", "L80 Z/M"),
        "L100 Z/S": ("L100 Z/S", "L100 Z/S"),
        "L100 Z/M": ("L100 Z/M", "L100 Z/M"),
        "L120 Z/S": ("L120 Z/S", "L120 Z/S"),
        "70X30": ("70X30", "70X30"),
        "90X30": ("90X30", "90X30"),
        "30X30": ("30X30", "30X30")
    },
    "Tipologia di mensola saldata (+)": {
        "Mensola saldata a filo superiore": ("MENS.FILO SUP", "MENSOLA SALDATA FILO SUPERIORE"),
        "Mensola saldata a filo inferiore": ("MENS.FILO INF", "MENSOLA SALDATA FILO INFERIORE")
    },
    "Compatibilità piede di base (+)": {
        "altezze": {
            "": ("", ""),
            "H90": ("XP90", "90"),
            "H100": ("XP100", "100"),
            "H150": ("XP150", "150")
        },
        "lunghezze": {
            "": ("", ""),
            "L300": ("L300", "L300"),
            "L350": ("L350", "L350"),
            "L400": ("L400", "L400"),
            "L450": ("L450", "L450"),
            "L500": ("L500", "L500"),
            "L550": ("L550", "L550"),
            "L600": ("L600", "L600")
        }
    },
    "Attacco gancio (+)": {
        "Attacco barra": ("ATT BARR", "ATTACCO BARRA"),
        "Attacco multilama": ("ATT M-LAME", "ATTACCO MULTILAMA"),
        "Attacco pannello forato": ("ATT PANN FOR", "ATTACCO PANNELLO FORATO")
    },
    "Orientamento Destro / Sinistro (+)": {
        "Destra": ("DX", "DX"),
        "Sinistra": ("SX", "SX")
    },
    "Posizioni multiple (+)": {
        "2 Posizioni": ("2P", "2 POSIZIONI"),
        "3 Posizioni": ("3P", "3 POSIZIONI")
    },
    "Altezza piede (+)": {
        "H90": ("H90", "H90"),
        "H100": ("H100", "H100"),
        "H150": ("H150", "H150")
    },
    "Predisposto per montante (+)": {
        "L80": ("L80", "PREDISPOSTO PER MONTANTE L80"),
        "L100/L120": ("L100/L120", "PREDISPOSTO PER MONTANTE L100/120")
    },
    "Asimmetrica (+)": {
        "AS240": ("AS240", "AS240"),
        "AS340": ("AS340", "AS340"),
        "AS440": ("AS440", "AS440")
    },
    "Lato della fresatura (+)": {
        "DX": ("FRES.DX", "FRESATURA LATO DESTRO"),
        "SX": ("FRES.SX", "FRESATURA LATO SINISTRO"),
        "Centrale": ("FRES.CTR", "FRESATURA CENTRALE")
    }
}
