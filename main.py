import os, struct, zlib

W, H = 1024, 1024
PAPER = (253, 251, 245)
INK = (17, 17, 17)
GREY = (96, 96, 96)
GOLD = (176, 124, 0)
NAVY = (16, 32, 64)
WHITE = (255, 255, 255)
RED = (178, 34, 34)
DARK = (60, 60, 60)

img = bytearray(W * H * 3)

def px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        img[i], img[i + 1], img[i + 2] = c

def fill(x, y, w, h, c):
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(W, x + w), min(H, y + h)
    for yy in range(y0, y1):
        b = (yy * W + x0) * 3
        for xx in range(x0, x1):
            i = b + (xx - x0) * 3
            img[i], img[i + 1], img[i + 2] = c

def hline(x, y, w, c, t=1):
    fill(x, y, w, t, c)

def png_bytes():
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw += img[y * W * 3:(y + 1) * W * 3]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(t, d):
        c = struct.pack(">I", len(d)) + t + d
        return c + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)

    out = b"\x89PNG\r\n\x1a\n"
    out += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    out += chunk(b"IDAT", comp)
    out += chunk(b"IEND", b"")
    return out

# Font bitmap 5x7: tiap glyph 7 baris, tiap baris 5 bit (bit 4 = kolom kiri).
FONT = {
    "A": (14, 17, 17, 31, 17, 17, 17),
    "B": (30, 17, 17, 30, 17, 17, 30),
    "C": (14, 17, 16, 16, 16, 17, 14),
    "D": (30, 17, 17, 17, 17, 17, 30),
    "E": (31, 16, 16, 30, 16, 16, 31),
    "F": (31, 16, 16, 30, 16, 16, 16),
    "G": (14, 17, 16, 23, 17, 17, 15),
    "H": (17, 17, 17, 31, 17, 17, 17),
    "I": (14, 4, 4, 4, 4, 4, 14),
    "J": (7, 2, 2, 2, 2, 18, 12),
    "K": (17, 18, 20, 24, 20, 18, 17),
    "L": (16, 16, 16, 16, 16, 16, 31),
    "M": (17, 27, 21, 21, 17, 17, 17),
}
FONT.update({
    "N": (17, 25, 21, 19, 17, 17, 17),
    "O": (14, 17, 17, 17, 17, 17, 14),
    "P": (30, 17, 17, 30, 16, 16, 16),
    "Q": (14, 17, 17, 17, 21, 18, 13),
    "R": (30, 17, 17, 30, 20, 18, 17),
    "S": (15, 16, 16, 14, 1, 1, 30),
    "T": (31, 4, 4, 4, 4, 4, 4),
    "U": (17, 17, 17, 17, 17, 17, 14),
    "V": (17, 17, 17, 17, 17, 10, 4),
    "W": (17, 17, 17, 21, 21, 27, 17),
    "X": (17, 17, 10, 4, 10, 17, 17),
    "Y": (17, 17, 10, 4, 4, 4, 4),
    "Z": (31, 1, 2, 4, 8, 16, 31),
})
FONT.update({
    "0": (14, 17, 19, 21, 25, 17, 14),
    "1": (4, 12, 4, 4, 4, 4, 14),
    "2": (14, 17, 1, 6, 8, 16, 31),
    "3": (31, 2, 4, 2, 1, 17, 14),
    "4": (2, 6, 10, 18, 31, 2, 2),
    "5": (31, 16, 30, 1, 1, 17, 14),
    "6": (6, 8, 16, 30, 17, 17, 14),
    "7": (31, 1, 2, 4, 8, 8, 8),
    "8": (14, 17, 17, 14, 17, 17, 14),
    "9": (14, 17, 17, 15, 1, 2, 12),
    " ": (0, 0, 0, 0, 0, 0, 0),
    ".": (0, 0, 0, 0, 0, 12, 12),
    ",": (0, 0, 0, 0, 12, 4, 8),
    ":": (0, 12, 12, 0, 12, 12, 0),
    ";": (0, 12, 12, 0, 12, 4, 8),
    "'": (4, 4, 8, 0, 0, 0, 0),
    "-": (0, 0, 0, 14, 0, 0, 0),
    "/": (1, 2, 2, 4, 8, 8, 16),
    "%": (25, 26, 2, 4, 8, 11, 19),
    "+": (0, 4, 4, 14, 4, 4, 0),
    "&": (12, 18, 20, 8, 21, 18, 13),
    "(": (2, 4, 8, 8, 8, 4, 2),
    ")": (8, 4, 2, 2, 2, 4, 8),
    "!": (4, 4, 4, 4, 4, 0, 4),
    "?": (14, 17, 1, 6, 4, 0, 4),
})

def tw(s, sc):
    return len(s) * 6 * sc

def glyph(ch, x, y, sc, c):
    g = FONT.get(ch)
    if not g:
        return
    for r in range(7):
        row = g[r]
        for col in range(5):
            if row >> (4 - col) & 1:
                fill(x + col * sc, y + r * sc, sc, sc, c)

def text(x, y, s, sc, c):
    s = s.upper()
    cx = x
    for ch in s:
        glyph(ch, cx, y, sc, c)
        cx += 6 * sc
    return cx

def ctext(y, s, sc, c):
    text((W - tw(s, sc)) // 2, y, s, sc, c)

def wrap(s, sc, maxw):
    lines, cur = [], ""
    for w in s.split(" "):
        t = (cur + " " + w) if cur else w
        if tw(t, sc) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def trunc(s, sc, maxw):
    if tw(s, sc) <= maxw:
        return s
    # Potong di batas kata terakhir yang masih muat, jangan di tengah kata.
    out = ""
    for w in s.split(" "):
        t = (out + " " + w) if out else w
        if tw(t + "..", sc) <= maxw:
            out = t
        else:
            break
    if not out:
        # Darurat: kata pertama pun tak muat, potong huruf seperti semula.
        out = s
        while out and tw(out + "..", sc) > maxw:
            out = out[:-1]
    return out + ".."

COL = {
    "EUROPE": (30, 64, 175),
    "MIDDLE EAST": (185, 28, 28),
    "ASIA": (217, 119, 6),
    "AFRICA": (21, 128, 61),
    "AMERICAS": (126, 34, 206),
    "TECH": (14, 116, 144),
    "MARKETS": (51, 65, 85),
    "CLIMATE": (101, 163, 13),
    "LEAD": (202, 138, 4),
}

LEAD = ("EUROPE",
    "KYIV MALL HIT IN DAYTIME STRIKES",
    "Russian strikes hit a Kyiv shopping centre and opera house area; at least 4 killed in Obolon mall, later drones killed 6 and injured 53 around the capital",
    "Perang makin mengenai warga sipil Kyiv setiap hari.")

NUMS = [
    ("4.000", "NEPAL DEAD"),
    ("100+", "MIGRANT BOAT"),
    ("20.000", "GAZA TENTS"),
    ("24%", "RUSSIAN PETROL"),
    ("419-4", "EPSTEIN VOTE"),
    ("500", "GAZA TROOPS"),
]

STORIES = [
    ("EUROPE", "GERMANY SUMMONS RUSSIAN ENVOY",
     "Berlin summoned Russia's ambassador after a strike damaged its embassy in Kyiv",
     "Serangan ke kedutaan memperdalam krisis diplomatik."),
    ("EUROPE", "DENMARK, FRANCE EYE NUCLEAR TIES",
     "Frederiksen meets Macron to sign a nuclear deterrence declaration",
     "Eropa mempersenjatai diri hadapi sabotase Rusia."),
    ("EUROPE", "EU TIGHTENS VISAS FOR RUSSIANS",
     "Ministers agreed tougher Schengen checks for Russian nationals",
     "Pengetatan keamanan meluas."),
    ("EUROPE", "UK, FRANCE DISMISS FAKE TRANSCRIPT",
     "Moscow summoned both envoys over a purported Macron-Burnham call; London and Paris call it fake",
     "Disinformasi jadi alat diplomasi."),
    ("EUROPE", "LE PEN WOULD REVERSE PALESTINE MOVE",
     "Le Pen says she would reverse France's recognition of Palestinian statehood if elected in 2027",
     "Pilpres 2027 sudah mengubah kebijakan luar negeri."),
    ("EUROPE", "RUSSIAN PETROL OUTPUT DOWN 24%",
     "Refineries suspended after Ukrainian drone attacks",
     "Serangan jarak jauh Ukraina mulai terasa."),
]

STORIES += [
    ("MIDDLE EAST", "TANKER HITS MINE IN HORMUZ",
     "IRGC Navy says an oil tanker exploded after hitting a sea mine leaving the Strait of Hormuz",
     "Jalur minyak dunia terancam."),
    ("MIDDLE EAST", "IRAN VOWS TO BREAK US BLOCKADE",
     "Iranian leaders pledge to break the naval blockade as the economy worsens",
     "Kebuntuan blokade memanas."),
    ("MIDDLE EAST", "US CUTS OFF UBL UAE BRANCHES",
     "Treasury cut a Pakistani lender's UAE branches from dollar access over Iran sanctions evasion",
     "Jaring sanksi meluas ke bank."),
    ("MIDDLE EAST", "EISENKOT CLOSER TO OUSTING NETANYAHU",
     "Bennett's faction partners break with him and will negotiate directly with PM-elect Eisenkot",
     "Pembentukan pemerintahan Israel berbalik."),
]

STORIES += [
    ("MIDDLE EAST", "GAZA STORMS FLOOD 20,000 TENTS",
     "Winter storms flooded thousands of shelters across Gaza",
     "Bencana kemanusiaan makin dalam."),
    ("MIDDLE EAST", "500 TROOPS FOR GAZA IN 60 DAYS",
     "Commander of the US-led stabilisation force says deployment from a Rafah base within 60 days",
     "Rencana Gaza pascaperang bergerak."),
    ("MIDDLE EAST", "RIYADH TOWER HIT BY MISSILE DEBRIS",
     "Debris from an intercepted Houthi missile hit an office tower, 4 injured",
     "Perang sampai ke ibu kota Saudi."),
    ("MIDDLE EAST", "SYRIA NAVY CHIEF KILLED IN SAUDI",
     "Houthi strike killed Syria's navy commander and three officers; blamed on a training error",
     "Insiden tembak kawan berbuntut regional."),
]

STORIES += [
    ("ASIA", "CHINA UNVEILS STEALTH FIGHTER",
     "AVIC showed a light single-engine stealth fighter, crewed and uncrewed",
     "Lompatan kekuatan udara China."),
    ("ASIA", "CHINA PATROLS AMID JAPAN TENSIONS",
     "PLA combat readiness patrols over the East China Sea",
     "Titik panas Asia memanas."),
    ("ASIA", "KIM ENDS STATE VISIT TO CHINA",
     "Kim Jong Un concluded his state visit after talks with Xi",
     "Poros Pyongyang-Beijing menguat."),
    ("ASIA", "NEPAL DECLARES 4,000 FLOOD DEAD",
     "People missing since August floods legally declared dead",
     "Penutup bagi ribuan keluarga."),
]

STORIES += [
    ("ASIA", "INDIA PASSES SEAT-EXPANSION BILLS",
     "Parliament passed bills to expand seat numbers",
     "Reformasi pemilu terbesar dalam puluhan tahun."),
    ("ASIA", "BOUGAINVILLE BID REJECTED 81-25",
     "PNG parliament rejected the independence bid",
     "Mimpi referendum kandas."),
    ("ASIA", "UNESCO LISTS INDIA'S MEHENDI",
     "Mehendi traditions inscribed on the Intangible Cultural Heritage list",
     "Kemenangan budaya India."),
    ("AFRICA", "100+ FEARED DEAD OFF MAURITANIA",
     "Migrant boat sank off Mauritania, over 100 feared dead",
     "Korban rute migrasi mematikan bertambah."),
    ("AFRICA", "UN WARNS OF FAMINE IN 3 NATIONS",
     "Guterres warned of famine risk in Sudan, South Sudan and Somalia",
     "El Nino, perang, dan harga pangan."),
    ("AFRICA", "UAE QUITS SUDAN PEACE GROUP",
     "UAE withdrew from the US-led Quad on Sudan",
     "Upaya damai retak."),
    ("AFRICA", "40+ ELEPHANTS DIE IN BOTSWANA",
     "Deaths followed a water pump failure, under investigation",
     "Kematian satwa misterius."),
]

STORIES += [
    ("AMERICAS", "SENATE PASSES EPSTEIN FILES BILL",
     "Senate unanimously passed the Epstein Files Transparency Act II; House voted 419-4; goes to Trump",
     "Transparansi sampai ke meja presiden."),
    ("AMERICAS", "HUANG FACES SENATE HEARING",
     "Nvidia chief Jensen Huang testifies publicly on China chips; Trump backed him",
     "Perang chip jadi sorotan publik."),
    ("AMERICAS", "TOP US COURT SPLIT ON GUN BANS",
     "Supreme Court appears divided over state assault weapons bans",
     "Hak senjata di mahkamah tertinggi."),
    ("AMERICAS", "CANADA HIT BY AI CYBERATTACK",
     "Export-permit system taken offline after an AI-driven cyberattack",
     "Serangan AI mengenai pemerintah."),
    ("AMERICAS", "US PROBES AIR-TRAFFIC OUTAGE",
     "Trump administration ordered a probe of the contractor behind the outage",
     "Gangguan mengganggu langit AS."),
    ("AMERICAS", "AFGHANS FACE DEPORTATION",
     "Afghans who aided the US face removal despite safety fears",
     "Sekutu ditinggal dalam bahaya."),
]

STORIES += [
    ("TECH", "BITCOIN HITS TWO-YEAR LOW",
     "Crashed after US warnings that AI could break encryption",
     "Ancaman AI mengguncang kripto."),
    ("TECH", "GOOGLE LAUNCHES GEMINI 4 LIVE",
     "Real-time AI, three times faster",
     "Lomba AI makin cepat."),
    ("TECH", "EU: META FAILED ON SCAM ADS",
     "Preliminary findings say Meta failed to curb AI-generated scam ads under the DSA",
     "Brussel lawan Big Tech."),
    ("TECH", "TECH GIANTS WARN ON ENCRYPTION",
     "Amazon, Anthropic and Google urge an encryption overhaul",
     "Raksasa teknologi membunyikan alarm."),
    ("MARKETS", "STOCKS RALLY ON AI SHARES",
     "Asian and European stocks rally, though gains look fragile",
     "Saham AI masih menggerakkan pasar."),
    ("CLIMATE", "RECORD EL NINO TO RUN INTO 2027",
     "Strongest El Nino on record expected to continue into 2027",
     "Cuaca ekstrem di depan."),
    ("MARKETS", "BAD BUNNY TOPS WRAPPED AGAIN",
     "Spotify Wrapped names Bad Bunny most-streamed artist for a record fifth time",
     "Rekor lima kali berturut-turut."),
]

def masthead():
    ctext(12, "THE WORLD TODAY", 6, INK)
    ctext(60, "THURSDAY, 3 DECEMBER 2026", 3, GOLD)
    hline(24, 88, 976, INK, 3)
    hline(24, 94, 976, INK, 1)

def lead():
    fill(24, 106, 108, 24, COL[LEAD[0]])
    text(32, 111, LEAD[0], 2, WHITE)
    text(24, 138, LEAD[1], 4, INK)
    yy = 172
    for ln in wrap(LEAD[2], 2, 976):
        text(24, yy, ln, 2, DARK)
        yy += 16
    text(24, yy + 4, "KENAPA PENTING: " + LEAD[3], 2, RED)

def strip():
    fill(24, 232, 976, 86, NAVY)
    text(36, 240, "HARI INI DALAM ANGKA", 2, WHITE)
    cw = 976 // 6
    for i, (n, lab) in enumerate(NUMS):
        cx = 24 + i * cw
        text(cx + (cw - tw(n, 4)) // 2, 260, n, 4, (212, 175, 55))
        ly = 292
        for ln in wrap(lab, 1, cw - 12)[:2]:
            text(cx + (cw - tw(ln, 1)) // 2, ly, ln, 1, WHITE)
            ly += 8

LEG = ["EUROPE", "MIDDLE EAST", "ASIA", "AFRICA", "AMERICAS",
       "TECH", "MARKETS", "CLIMATE", "LEAD"]

def legend():
    tot = sum(14 + 4 + tw(r, 1) for r in LEG) + 12 * (len(LEG) - 1)
    x, y = (W - tot) // 2, 330
    for r in LEG:
        fill(x, y, 14, 14, COL[r])
        text(x + 18, y + 4, r, 1, INK)
        x += 14 + 4 + tw(r, 1) + 12

def story(x, y, w, s):
    reg, head, summ, why = s
    fill(x, y, 6, 44, COL[reg])
    hx = x + 12
    yy = y
    for ln in wrap(head, 2, w - 12)[:2]:
        text(hx, yy, ln, 2, INK)
        yy += 15
    text(hx, yy, trunc(summ, 1, w - 12), 1, DARK)
    yy += 9
    text(hx, yy, trunc("KENAPA PENTING: " + why, 1, w - 12), 1, RED)
    return 48

def main():
    fill(0, 0, W, H, PAPER)
    masthead()
    lead()
    strip()
    legend()
    xs = (24, 356, 688)
    per = (len(STORIES) + 2) // 3
    for c in range(3):
        y = 360
        for s in STORIES[c * per:(c + 1) * per]:
            story(xs[c], y, 312, s)
            y += 48
    hline(24, 990, 976, INK, 1)
    ctext(996, "THE WORLD TODAY - 3 DECEMBER 2026", 1, GREY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.png"), "wb") as f:
        f.write(png_bytes())

if __name__ == "__main__":
    main()
