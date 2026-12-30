# APEX Skills Index Ω

مخزن خودکارِ اسکیل‌های ایجنت‌های هوش مصنوعی — با دسته‌بندی چندبرچسبی.
An auto-updating index of AI agent skills with **multi-label categories**.

## ایده اصلی / Core idea
هر اسکیل فقط **یک رکورد** در `data/skills.json.gz` دارد، اما می‌تواند در چند دسته باشد.
صفحه‌های `categories/` به‌صورت خودکار از همان یک رکورد ساخته می‌شوند؛
پس اسکیلِ «game UI» هم در `categories/game.md` هست، هم در `categories/ui.md` —
بدون کپی تکراری و بدون ناهماهنگی هنگام آپدیت.

Each skill has **one canonical record** but many categories. Category pages are
generated views, so a game-UI skill appears in both `game` and `ui`.

## آپدیت خودکار / Auto-update
GitHub Actions هر روز اسکیل‌های جدید را کشف، دسته‌بندی و ایندکس را بازسازی می‌کند
و فقط در صورت تغییر واقعی کامیت می‌زند.

## مجوز و ایمنی / License & safety
این مخزن فقط **ایندکس و لینک** به منبع اصلی است؛ محتوای اسکیل‌ها کپی نمی‌شود
مگر با مجوز صریح و ذکر منبع. درج در این فهرست گواهی ایمنی نیست —
قبل از نصب هر اسکیل، `SKILL.md` و اسکریپت‌هایش را بخوانید.

Index-and-link only; no upstream content is copied without a permissive license
and attribution. Listing is not a safety certification — read a skill before installing it.

See `docs/spec.md` and `docs/research.md`.
