import os
from datetime import datetime, timedelta, timezone

# ── API ───────────────────────────────────────────────────────────────────────
YOUTUBE_API_KEY = os.environ.get("YOUTUBE_API_KEY", "")

# ── Critérios de qualidade (Bíblia, Jesus, Mistérios & Provas Históricas) ──────
CHANNEL_MAX_AGE_DAYS       = 180     # canais criados há no máximo 6 meses
VIDEO_MAX_AGE_DAYS         = 30      # vídeos postados nos últimos 30 dias
VIDEO_MIN_VIEWS            = 15_000  # mínimo de 15k views
VIDEO_MIN_VIEWS_PER_DAY    = 500     # velocidade média mínima desde a publicação
VIDEO_MIN_DURATION_SECONDS = 480     # 8 minutos ou mais (documentários / explicações)

# ── Exclusões (orações, louvor, pregação ao vivo + podcasts/vlogs/gameplay/GTA6)
EXCLUDED_TERMS = [
    # Orações, rezas, louvores e conteúdos devocionais que não são o foco
    "oração", "oracao", "orações", "oracoes",
    "oração da manhã", "oração da noite", "oração poderosa", "oração para dormir",
    "salmo para dormir", "terço", "terco", "novena", "rosary",
    "prayer", "morning prayer", "night prayer", "healing prayer",
    "guided prayer", "sleep prayer", "prayer for sleep",
    "oración", "oracion", "oraciones", "oración de la mañana",
    "oración de la noche", "oración poderosa", "rezar",
    "louvor", "louvores", "adoração", "adoracao", "worship", "alabanza",
    "gospel music", "hino", "hinário", "hinario",
    "sleep music", "música para dormir", "musica para dormir",
    "culto ao vivo", "pregação ao vivo", "pregacao ao vivo",
    "sermão ao vivo", "missa ao vivo", "misa en vivo",
    # Formatos não-dark / jogos
    "gta 6", "gta6", "gta vi", "grand theft auto 6", "grand theft auto vi",
    "podcast", "cortes", "podcast clip", "vlog", "daily vlog",
    "react", "reaction", "reagindo", "reaccionando",
    "gameplay", "walkthrough", "playthrough", "let's play", "lets play",
    "livestream", "live stream", "ao vivo", "en vivo",
    "entrevista", "interview", "#shorts",
]

# ── Idiomas de busca (PT + EN + ES) ───────────────────────────────────────────
LANGUAGES = [
    ("pt", "BR", "Português 🇧🇷"),
    ("en", "US", "English 🇺🇸"),
    ("es", "ES", "Español 🇪🇸"),
]

# ── Termos de busca por idioma ────────────────────────────────────────────────
# Cota: 6 termos × 3 idiomas × 2 faixas (medium + long) × 100 = 3.600 units/run
# Limite diário gratuito: 10.000 units → seguro mesmo se rodar junto com outro robô
SEARCH_TERMS = {
    "pt": [
        "misterios da biblia",
        "provas historicas biblia arqueologia",
        "jesus historia real evidencias",
        "segredos biblia apocrifos",
        "profecias biblicas explicadas",
        "arqueologia biblica descobertas",
    ],
    "en": [
        "biblical mysteries explained",
        "archaeological evidence bible",
        "historical evidence jesus",
        "banned books bible mysteries",
        "bible prophecies explained",
        "ancient biblical discoveries",
    ],
    "es": [
        "misterios de la biblia",
        "pruebas historicas biblia arqueologia",
        "jesus historia real evidencias",
        "libros prohibidos biblia misterios",
        "profecias biblicas explicadas",
        "arqueologia biblica descubrimientos",
    ],
}

# Faixas buscadas na YouTube API para cobrir tudo >= 8 min (4-20 min + >20 min)
DURATION_BUCKETS = ["medium", "long"]

MAX_RESULTS_PER_TERM = 50

# ── Datas ─────────────────────────────────────────────────────────────────────
NOW = datetime.now(timezone.utc)
CHANNEL_MIN_CREATED    = NOW - timedelta(days=CHANNEL_MAX_AGE_DAYS)
VIDEO_MIN_PUBLISHED    = NOW - timedelta(days=VIDEO_MAX_AGE_DAYS)
SEARCH_PUBLISHED_AFTER = VIDEO_MIN_PUBLISHED.strftime("%Y-%m-%dT%H:%M:%SZ")

# ── Saída ─────────────────────────────────────────────────────────────────────
REPORTS_DIR = "reports"

# ── Subnichos Bíblicos (classificação automática + compatibilidade/formato) ───
DARK_SUBNICHES = [
    ("Provas Históricas & Arqueologia", [
        "arqueolog", "archaeolog", "evidenc", "evidênc", "prova", "provas", "pruebas",
        "historic", "históric", "manuscrit", "manuscript", "dead sea", "mar morto",
        "mar muerto", "qumran", "jerusalem", "jerusalém", "descobert", "discover",
        "descubrim", "artifact", "artefato", "inscrição", "inscripcion", "inscription",
        "excavat", "escavação", "egito", "egypt", "egipto",
        "babilonia", "babilônia", "babylon",
    ]),
    ("Jesus & Vida Histórica", [
        "jesus", "cristo", "christ", "nazare", "nazaré", "nazareth", "crucific",
        "crucifix", "resurre", "resurrect", "ressurre", "messiah", "messias",
        "apostol", "apóstol", "discipul", "discípul", "evangelho", "gospel",
        "milagre", "miracle", "milagro", "judas", "pilatos", "pilate",
        "maria madalena", "mary magdalene", "shroud", "sudário", "sudario",
    ]),
    ("Mistérios & Livros Ocultos", [
        "misterio", "mistério", "mystery", "mysteries", "segredo", "secreto",
        "secret", "apocrif", "apócrif", "apocrypha", "proibido", "prohibid",
        "banned", "enoch", "enoque", "enoc", "nephilim", "nefilins", "gigante",
        "giant", "anjos caidos", "fallen angels", "arca", "ark", "eden", "éden",
        "torre de babel", "tower of babel", "diluvio", "dilúvio", "flood", "iceberg",
    ]),
    ("Profecias & Apocalipse", [
        "profecia", "profecía", "prophec", "apocalipse", "apocalipsis", "revelation",
        "fim dos tempos", "end times", "fin de los tiempos", "anticristo", "antichrist",
        "daniel", "ezequiel", "ezekiel", "sinal", "sinais", "sign", "signs",
        "señales", "armagedom", "armageddon", "rapture", "arrebatamento",
    ]),
    ("Histórias & Enigmas Bíblicos", [
        "antigo testamento", "old testament", "antiguo testamento", "moises", "moisés",
        "moses", "salomao", "salomão", "solomon", "davi", "david", "abraao",
        "abraão", "abraham", "noe", "noé", "noah", "sodoma", "sodom", "gomorra",
        "gomorrah", "exodo", "êxodo", "exodus", "dez pragas", "ten plagues",
        "golias", "goliath", "biblia", "bíblia", "bible",
    ]),
]

DARK_CHANNEL_COMPAT = {
    "Provas Históricas & Arqueologia": 98,
    "Jesus & Vida Histórica":          97,
    "Mistérios & Livros Ocultos":      98,
    "Profecias & Apocalipse":          95,
    "Histórias & Enigmas Bíblicos":    96,
    "Educação":                        88,
    "Entretenimento":                  80,
}

DARK_CHANNEL_FORMAT = {
    "Provas Históricas & Arqueologia": "Mapas antigos + fotos de escavações/manuscritos + narração documental",
    "Jesus & Vida Histórica":          "Cenas históricas cinematográficas + fontes romanas/judaicas + narração",
    "Mistérios & Livros Ocultos":      "Pergaminhos animados + arte épica sombria + narração investigativa",
    "Profecias & Apocalipse":          "Linhas do tempo + simbolismo visual + ritmo de mistério e revelação",
    "Histórias & Enigmas Bíblicos":    "Storytelling cinematográfico + reconstruções visuais + sound design épico",
}
