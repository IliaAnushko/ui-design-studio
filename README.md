# UI/UX Design Studio

**Флагманский дизайн-инженерный плагин для Google Antigravity (`v1.4.0`)**  
Превращает агента из генератора «типовых ИИ-шаблонов» в связку **Арт-директора и Senior Design Engineer** с жёсткой фильтрацией визуального слопа, токенной дисциплиной, живой библиотекой микро-виджетов, UI-звуком и тактильной физикой интерфейсов.

> **Стек по умолчанию:** `React + Vite / Next.js + Tailwind CSS + Motion (motion/react) + Motion Primitives + Base UI + Sonner`  
> *(Поддерживается также чистый HTML/CSS/WAAPI без сборки — если проект не использует npm.)*

---

## Зачем нужен этот плагин

Большинство ИИ-генераторов фронтенда раз за разом выдают одинаковую картинку: отцентрированный Hero с градиентным заголовком, шрифт `Inter`, кислотный фиолетовый неон, три одинаковые карточки в ряд, безжизненные кнопки и нумерацию `01 / КАТЕГОРИЯ` над каждым блоком.

**UI/UX Design Studio** решает эту проблему системно: разделяет работу на три строгих последовательных этапа и проверяет каждый пиксель, токен и миллисекунду анимации до сдачи результата.

| Обычная генерация ИИ | С плагином UI/UX Design Studio |
| :--- | :--- |
| Три одинаковые карточки в ряд и центрированный Hero | Асимметрия `DESIGN_VARIANCE = 9`, дробные сетки, открытые полосы на `border-t` / `divide-y` |
| Случайные цвета, `#000000`, фиолетово-синий неон | Тонированные глубокие поверхности (`surface-1..3`), максимум 1 сдержанный акцент (`saturation < 80%`) |
| Дефолтный `Inter` на любой задаче | Выразительная типографика с полной поддержкой кириллицы (`Tektur`, `Onest`, `Golos Text`, `Manrope`, `Geist`) |
| «Деревянные» ховеры, `scale(0)` и `ease-in` | Физика Эмиля Ковальского: `--ease-out`, отклик `:active { scale(0.97) }`, прерываемые переходы |
| Самописные багованные вкладки и поповеры | Локальные токен-шаблоны **Motion Primitives** + каталог из 97 анимационных идей **DesignBookmark Motion** |
| Немые клики или тормозящие внешние аудио-CDN | Подбор коротких UI-звуков через **Openverse API** с локальным скачиванием, CC0/CC-BY и тумблером mute |
| Перезапись стилей проекта при доработке | Режим импорта дизайн-библиотек (код, Tailwind, **Figma**) + строгая защита форм, логики и SEO `H1` |

---

## Главные преимущества

### 1. Жёсткий 3-этапный дизайн-конвейер без противоречий
Каждый из 5 встроенных скиллов включается ровно на своём шаге и не ломает правила соседнего:

1. **Этап 1 — Токены и дизайн-система (`ui-ux-pro-max` или Импорт бренда):**
   - **С нуля (Вариант А):** локальный поисковый движок `search.py` с базами данных (`80` стилей, `194` палитры, `74` шрифтовые пары, `141` UX-гайд, `105` иконок, `25` типов графиков, `23` стека) генерирует `MASTER.md` и `tokens.css`, после чего система калибруется и **обязательно показывается пользователю на утверждение до написания UI-кода**.
   - **Из существующего дизайна (Вариант Б):** автоматический обход генерации чужой палитры. Плагин считывает токены напрямую из вашего кода (`tokens.css`, Tailwind `@theme`, `shadcn/ui`, `Base UI`), из **Figma** (через `figma-design-to-code`, `get_variable_defs`, `get_design_context`, `get_code_connect_map`) или по скриншотам сайта-референса — и привязывает все виджеты к цветам вашего бренда.
2. **Этап 2 — Анти-слоп фильтр композиции (`design-taste-frontend`):**
   - Банит `Inter`, `#000000`, `NO 3-Column Card Layouts`, `ANTI-CENTER BIAS`, градиентную заливку на `H1`, внешние glow-ореолы и эмодзи вместо SVG.
   - Убирает дешёвый «ИИ-декор»: нумерованные eyebrow-подписи `01 / ...`, технические ярлыки над виджетами (`LIVE DEMO`, `СИМУЛЯТОР`) и служебный мусор в `<footer>` (`DESIGN_VARIANCE`, версии движка).
   - Требует состояния `loading`, `empty`, `error`, `:active` и жёсткий коллапс сеток на мобильных (`< 768px`).
3. **Перед Этапом 3 — Интерактивный выбор звука и виджетов:**
   - Перед сборкой виджетов агент отдельно уточняет у вас два вопроса:
     1. Добавить ли в интерфейс деликатные **UI-звуки** (`Openverse API` — без ключа, со скачиванием `.mp3` в `public/audio/` и обязательным переключателем `SoundToggle`)?
     2. Поискать ли готовые анимационные микро-виджеты под задачу в каталоге **`designbookmark.com/motion`**?
4. **Этап 3 — Инженерия виджетов, звук и стекло (`emil-design-eng` + `animate` + `Motion Primitives` + `antigravity-design-expert`):**
   - **Физика и тайминги Эмиля Ковальского:** отказ от анимаций на частых шорткатах (100+ раз в день), UI-переходы `< 300ms`, закрытие быстрее открытия, запрет `ease-in` и `scale(0)` (вход строго от `scale(0.95) + opacity: 0`), `transform-origin` от триггера для поповеров, изоляция ховера в `@media (hover: hover) and (pointer: fine)` и уважение `prefers-reduced-motion` через `<MotionConfig reducedMotion="user">`.
   - **Пространственный Liquid Glass:** полупрозрачные панели с `backdrop-filter: blur`, тонким `1px` бордером, верхним бликом `inset 0 1px 0`, тенями в тон холста и фиксированным микро-шумом `pointer-events: none`.
   - **Неприкосновенность логики:** при редизайне готовых страниц категорически запрещено ломать или удалять существующие `<form>`, `<input>`, обработчики событий, роутинг и SEO-заголовки `H1`.

---

### 2. Готовая оффлайн-библиотека шаблонов `Motion Primitives` + `SoundToggle`
Внутри `skills/emil-design-eng/templates/` лежат **12 вычищенных TypeScript-файлов** (10 UI-компонентов и 2 React-хука), заранее переведённых на CSS-токены (`--color-*`, `--radius-*`, `--shadow-panel`), строгий React 19 и правила доступности:

| Шаблон | Назначение | Зависимости / Авто-хуки |
| :--- | :--- | :--- |
| `animated-background.tsx` | Плавное `layoutId`-перетекание табов, фильтров и сегментных кнопок | `motion`, `clsx`, `tailwind-merge` |
| `transition-panel.tsx` | Морфинг экранов, шагов и панелей (`AnimatePresence mode="popLayout"`, `blur(2px)`) | `motion`, `clsx`, `tailwind-merge` |
| `sliding-number.tsx` | Табличный перекат целых, дробных и отрицательных чисел в калькуляторах и счётчиках | `motion`, `react-use-measure` |
| `text-morph.tsx` | Посимвольный морфинг коротких статусов и лейблов кнопок | `motion`, `clsx`, `tailwind-merge` |
| `morphing-popover.tsx` | Поповер из триггера с закрытием по `Escape` и клику вне области | `motion` + `hooks/useClickOutside.tsx` |
| `morphing-dialog.tsx` | Модал с `Focus`-ловушкой, порталом, клавишей `Escape` и токенным фоном | `motion` + `hooks/useClickOutside.tsx` |
| `disclosure.tsx` | Плавное раскрытие/сворачивание секций с клавиатурной навигацией | `motion`, `clsx`, `tailwind-merge` |
| `toolbar-expandable.tsx` | Переиспользуемый плавающий тулбар с динамической высотой | `motion`, `react-use-measure` + `useClickOutside.tsx` |
| `tilt.tsx` | Деликатный 3D-наклон для фокусных карточек (только для указателя `mouse`) | `motion` |
| `sound-toggle.tsx` | Тактильный переключатель UI-звука («Звук вкл / выкл») с учётом `prefers-reduced-motion` | `clsx`, `tailwind-merge` + `hooks/useSoundEffect.ts` |

Быстрая оффлайн-установка в проект скриптом `add_template.py`:

```powershell
# Посмотреть все доступные шаблоны и нужные npm-зависимости
python "<путь-к-плагину>\skills\emil-design-eng\scripts\add_template.py" --list

# Установить выбранные виджеты, нужные хуки и src/lib/utils.ts в React-проект
python "<путь-к-плагину>\skills\emil-design-eng\scripts\add_template.py" --project "<корень-проекта>" animated-background transition-panel sliding-number sound-toggle
```

---

### 3. Каталог виджетов `DesignBookmark Motion` (97 паттернов)
Внутри `skills/emil-design-eng/data/designbookmark-motion.json` закеширован полный индекс каталога `designbookmark.com/motion` (`74` бесплатных и `23` PRO, категории `Buttons`, `Inputs`, `Navigation`, `Cards`, `AI`, `Text`).

```powershell
# Оффлайн-поиск подходящих бесплатных виджетов прямо из sandbox
python "<путь-к-плагину>\skills\emil-design-eng\scripts\designbookmark_motion.py" search "copy button" --free-only

# Выгрузить открытый HTML/CSS/JS исходник бесплатного виджета для портирования в React/tokens.css
python "<путь-к-плагину>\skills\emil-design-eng\scripts\designbookmark_motion.py" fetch copy-button
```

*(PRO-элементы используются только как вдохновение/концепт — плагин никогда не обходит платные ограничения.)*

---

### 4. Подбор UI-звуков через `Openverse Audio API`
Анонимный поиск открытых звуковых эффектов без API-ключа (`scripts/openverse_audio.py`):
- отсеивает длинные треки (`--max-ms`), фильтрует по лицензиям `cc0`, `pdm`, `by`;
- скачивает `.mp3` локально в `public/audio/` проекта (без зависимости от сторонних CDN) и при необходимости записывает CC-BY атрибуцию в `CREDITS.md`;
- подключается в паре с `SoundToggle` и `useSoundEffect.ts` (громкость `0.15–0.28`, анти-спам `cooldownMs`, тихий режим при `prefers-reduced-motion`, ноль звуков на hover).

```powershell
# Найти короткие клики или поп-эффекты под CC0 / CC-BY
python "<путь-к-плагину>\skills\emil-design-eng\scripts\openverse_audio.py" search "ui click" --max-ms 2500

# Скачать выбранный трек в проект
python "<путь-к-плагину>\skills\emil-design-eng\scripts\openverse_audio.py" download "<uuid-или-url>" --out "<проект>\public\audio\click.mp3" --credits "<проект>\CREDITS.md"
```

---

### 5. Тонкая настройка «крутилок» под любую задачу
В `rules/AGENTS.md` по умолчанию зашит пресет **Art Gallery Mode (`9 / 7 / 3`)**, который легко переопределяется под задачу:

- **`DESIGN_VARIANCE = 9`** — смелая асимметрия, дробные сетки, открытая вёрстка.
- **`MOTION_INTENSITY = 7`** — упругие пружинные переходы без перегруза и паразитного дёрганья.
- **`VISUAL_DENSITY = 3`** — много воздуха; для плотных админок и аналитических дашбордов значение поднимается до `8–9` (карточки заменяются на `border-t`/`divide-y` и табличный моноширинный шрифт).

---

## Структура репозитория

```text
ui-design-studio/
├── plugin.json                                     # Манифест плагина Antigravity и стартовые промпты
├── README.md                                       # Документация и описание возможностей
├── rules/
│   └── AGENTS.md                                   # Единый 3-этапный регламент, опрос Этапа 3 и анти-слоп чеклист
└── skills/
    ├── ui-ux-pro-max/                              # Генератор дизайн-систем, токенные CSV-базы и search.py
    ├── design-taste-frontend/                      # Анти-слоп фильтр композиции и запретов AI Tells
    ├── emil-design-eng/                            # Физика Эмиля Ковальского, templates/, data/, scripts/ (add_template, designbookmark_motion, openverse_audio)
    ├── animate/                                    # Пошаговое проектирование анимаций, RECIPES.md, pick-ui-library
    └── antigravity-design-expert/                  # Пространственное стекло, микро-шум и защита логики редизайна
```

---

## Установка в Google Antigravity

Клонируйте репозиторий в директорию глобальных плагинов Antigravity:

**Windows (PowerShell):**
```powershell
git clone https://github.com/TylerKks11/ui-design-studio.git "$env:USERPROFILE\.gemini\config\plugins\ui-design-studio"
```

**macOS / Linux:**
```bash
git clone https://github.com/TylerKks11/ui-design-studio.git "$HOME/.gemini/config/plugins/ui-design-studio"
```

После клонирования плагин автоматически подхватится Antigravity. Проверить статус и включать/выключать его можно в **Plugins Manager** (`UI/UX Design Studio`).

Для всех скриптов (`search.py`, `add_template.py`, `designbookmark_motion.py`, `openverse_audio.py`) требуется только стандартный **Python 3.x** (без сторонних pip-зависимостей).

---

## Примеры промптов для старта

- **Новый продукт с нуля:**  
  `Спроектируй сайт или дашборд на React + Tailwind + Motion Primitives строго в 3 этапа (9/7/3)`
- **Интерактивный виджет без шаблонного ИИ-вида:**  
  `Собери интерактивный виджет по правилам emil-design-eng и компонентам Motion Primitives без ИИ-слопа`
- **Безопасный редизайн готового проекта или импорт из Figma:**  
  `Сделай редизайн существующей страницы без изменения логики, форм и SEO-заголовков H1`

---

## Благодарности и первоисточники

Плагин объединяет и адаптирует в единый бесшовный конвейер лучшие открытые практики и открытые API дизайн-инженерии:
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) — база знаний и генератор `MASTER.md` / токенов;
- [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) — строгий фильтр `design-taste-frontend` против шаблонных паттернов ИИ;
- [emilkowalski/skills](https://github.com/emilkowalski/skills) — методология `emil-design-eng` и `animate`;
- [ibelick/motion-primitives](https://github.com/ibelick/motion-primitives) — основа для локальных React + Motion + Tailwind компонентов;
- [DesignBookmark Motion](https://designbookmark.com/motion) — открытый каталог анимационных микро-виджетов;
- [Openverse Audio API](https://api.openverse.org) — открытая библиотека звуковых эффектов с поддержкой Creative Commons;
- Опубликовано и собрано в единый плагин: [@TylerKks11](https://github.com/TylerKks11).
