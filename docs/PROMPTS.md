# Промты генерации Асы — полный реестр

Запрос заказчика 2026-12-03: показать все промты. Здесь — реестр того,
чем реально генерилась Аса.

**Как читать:** каждый промт = ОБЩИЙ БЛОК + УНИКАЛЬНЫЙ БЛОК. Общий блок
повторялся в каждом вызове дословно; уникальные блоки ниже — в точном
виде, как ушли в генерацию. Полный промт = склейка двух частей.

**Попытки 1–8 (анкоры) и p09/p10:** тексты частично — в
`docs/ATTEMPTS.md` (разделы «Промт (сокращённо)»). Дословно не
восстанавливаю: не выдумываю историю.

**Референс:** все генерации шли с `assets/refs/asa_ref01_face_panel.jpg`
как входным изображением (face anchor / identity lock).

---

## Общий блок (входит в каждый промт, дословно)

```
Single illustration, not a manga page: one girl only, ONE figure centered
in a tall vertical composition, [ФОН]. NO panel borders, NO page layout,
NO second depiction. Draw the same character from the reference.
IDENTITY LOCK: same person — long oval face, small pointed chin, large
dark eyes with big round dark irises and thick lashes, viewer's right eye
slightly higher than the left, small nose, small mouth set low, light
blush on the cheeks. [ВОЛОСЫ] [ЗАКОЛКА] No glasses. [ФИГУРА] [ОДЕЖДА]
[СВЕТ] [ПОЗА] [БЕЗОПАСНОСТЬ] COUNT CHECK: one girl, one head, two eyes,
one nose, one mouth, two arms, two hands, two legs, both feet visible.
```

Типовые значения полей:

- `[ВОЛОСЫ]` — LONG STRAIGHT JET-BLACK hair only, blunt fringe, side locks
  down to the chin, glossy highlight bands. (с v1.4 — только чёрные)
- `[ЗАКОЛКА]` — A flower hairpin with ribbons on the RIGHT side of the
  image as the viewer sees it.
- `[ФИГУРА]` — TALL slender adult figure, about seven heads high, long
  legs, narrow sloping shoulders.
- `[СВЕТ]` — Smooth coloring with soft gradients, screentone accents,
  strong deliberate light and shadow.
- `[БЕЗОПАСНОСТЬ]` — Fully clothed, modest, non-sexualized. (+ для
  купальников: Tasteful pin-up illustration, fully covered, no nudity)

---

## Цветовые варианты p11–p13 (канон-выбор)

- **p11 / colorA (канон, «1 стиль»):**
  `DESIGN: sailor-style top with a light collar and a deep red ribbon, a SHORT pleated mini skirt above the knee, dark navy skin-tight glossy sheer tights that hug every contour of the legs with bright highlights along the shins, dark loafers. COLOR PALETTE: navy blue, white, red. POSE: standing relaxed, arms at her sides, calm expression.`

- **p12 / colorB (отклонён):**
  `DESIGN: sailor-style top with a light cream collar and a deep burgundy ribbon, a SHORT pleated mini skirt above the knee, dark brown skin-tight glossy sheer tights that hug every contour of the legs with bright highlights along the shins, brown loafers. COLOR PALETTE: warm cream, camel brown and burgundy, autumn tones. POSE: standing relaxed, arms at her sides, calm expression.`

- **p13 / colorC (отклонён):**
  `DESIGN: sailor-style top with a white collar and a teal ribbon, a SHORT pleated mini skirt above the knee, black skin-tight glossy sheer tights that hug every contour of the legs with bright highlights along the shins, dark shoes. COLOR PALETTE: pastel light blue, white and soft teal, cool airy tones. POSE: standing relaxed, arms at her sides, calm expression.`

---

## Позы 14–17 (канон v1.4: стиль 1, чёрные волосы)

Одежда во всех: `DESIGN (fixed): navy-blue sailor top with white collar
and bright red ribbon, SHORT pleated navy mini skirt above the knee,
black skin-tight glossy sheer tights with highlights along the shins,
black loafers. COLOR: navy blue, white, red.`

- **pose01_stretch:** `POSE: standing, both arms stretched high above her head, hands clasled, eyes half closed in a gentle sleepy yawn, relaxed happy face.`
- **pose02_spin:** `POSE: spinning gently in place, seen from the front at eye level, long hair and ribbon swaying, one hand lightly holding her ribbon, bright cheerful smile. The skirt stays fully covering and still.`
- **pose03_sit:** `POSE: sitting on the floor, knees hugged to her chest, arms wrapped around her shins, chin resting on her knees, warm gentle smile, seen slightly from the side at eye level. The skirt stays fully covering.` (ФОН: plain soft background; one figure)
- **pose04_tiptoe:** `POSE: standing up on tiptoes, hands clasped behind her back, straight upright posture, playful curious smile, seen from the front at eye level.`

---

## Пин-апы 18–23 (регистр «гача-фансервис», вне школьной формы)

- **pinup01_sundress:**
  `OUTFIT — casual summer clothes, NOT a school uniform: navy-blue summer sundress with white trim and a small red ribbon at the chest, a straw sun hat held in one hand. A light breeze lifts her hair slightly. POSE: standing relaxed, gentle warm smile.`

- **pinup02_home:**
  `OUTFIT — casual home clothes, NOT a school uniform: oversized navy-blue knit sweater falling to mid-thigh, dark sheer tights with soft highlights. POSE: sitting on a simple sofa, hugging a cushion to her chest, legs tucked beside her, cozy content smile, seen from the front at eye level.` (ФОН: plain soft interior background)

- **pinup03_lemonade:**
  `OUTFIT — casual summer clothes, NOT a school uniform: white blouse with rolled-up sleeves, navy-blue casual shorts with a red ribbon belt, white sneakers. POSE: standing with one foot slightly forward, holding a glass of lemonade in one hand, cheerful smile.`

- **pinup04_onepiece (максимум регистра):**
  `OUTFIT: navy-blue one-piece swimsuit with a small red ribbon at the shoulder, classic sporty cut, full coverage. POSE: standing on the sand, one hand shading her eyes, warm bright smile. Tasteful pin-up illustration, fully covered, no nudity, non-sexualized.` (ФОН: sunny beach)

- **pinup05_retro:**
  `OUTFIT: retro two-piece swimsuit — navy-blue top with a red ribbon at the center and high-waisted navy bottoms with full modest coverage like shorts. POSE: sitting on a beach towel, hugging her knees, gentle happy smile, seen from the front at eye level.` (ФОН: sunny beach)

- **pinup06_shore:**
  `OUTFIT: navy-blue one-piece swimsuit with white side stripes, classic cut, full coverage. POSE: walking along the water edge, holding her sandals in one hand, looking back over her shoulder with a bright smile.` (ФОН: sunny shore)

---

## Батч 24–33 («10 выстрелов»)

Одежда «канон» — как в разделе 14–17.

- **shot01_idle:** `POSE: neutral idle stance for a game sprite, arms relaxed at her sides, calm gentle smile, seen from the front at eye level.`
- **shot02_happy:** `POSE: happy, hands clasped together in front of her chest, bright joyful smile, seen from the front at eye level.`
- **shot03_jump:** `POSE: a small cheerful jump in place, both fists raised near her shoulders, hair bouncing, delighted open smile, seen from the front at eye level. The skirt stays fully covering and still.`
- **shot04_chair:** `POSE: sitting on a simple wooden chair, an open book resting on her lap, hands on the pages, thoughtful gentle smile, seen from the front at eye level. The skirt stays fully covering.`
- **shot05_hairpin:** `POSE: standing, one hand raised adjusting the flower hairpin at her hair, head slightly tilted, soft smile, seen from the front at eye level.`
- **shot06_ball:** `OUTFIT: navy-blue one-piece swimsuit with a small red ribbon at the shoulder, classic cut, full coverage. POSE: standing, holding a big striped beach ball against her side with one arm, cheerful smile.` (ФОН: sunny beach; + Tasteful pin-up…)
- **shot07_hairup:** `OUTFIT: navy-blue one-piece swimsuit with white side stripes, classic cut, full coverage. POSE: standing, both hands gathering her long hair behind her head, elbows out, calm smile.` (ФОН: sunny beach; + Tasteful pin-up…)
- **shot08_cocoa:** `OUTFIT — casual home clothes, NOT a school uniform: oversized navy-blue knit sweater, dark sheer tights. POSE: standing, holding a big mug of cocoa with both hands near her chest, steam rising, cozy happy smile.` (ФОН: warm interior)
- **shot09_summer:** `OUTFIT — casual summer clothes, NOT a school uniform: white summer dress with a small red ribbon at the waist, a straw hat worn on her head. POSE: standing, hugging a thin book to her chest with one arm, warm smile.`
- **shot10_wave:** `POSE: greeting, one hand raised in a friendly wave, open cheerful smile, seen from the front at eye level.`

---

## Служебные правила промтов (почему они выглядят так)

- «Single illustration, not a manga page…» — обязательный блок против
  мультипанельности (попытки 4–5 давали диаптих и страницу).
- «COUNT CHECK» — защита от лишних конечностей/дублей.
- «TALL slender adult figure, about seven heads high» — требование роста
  (замеры: лучший результат ≈6.4 головы, p09).
- «JET-BLACK hair only» — уточнение заказчика (v1.4).
- «Fully clothed, modest, non-sexualized» — граница регистра стоит прямо
  в промте; «Tasteful pin-up illustration, fully covered, no nudity» —
  для купальников.
