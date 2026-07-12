import flet as ft
import json

async def main(page: ft.Page):
    page.title = "DietTime"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.theme_mode = ft.ThemeMode.DARK
    page.scroll = "adaptive"
    page.padding = 12
    page.window_maximizable = False
    page.window_resizable = True

    # Dark theme palette
    primary_color = "#7CC9A1"
    secondary_color = "#62B58E"
    bg_color = "#101614"
    card_bg = "#18201D"
    card_border = "#24302B"
    muted_text = "#AAB7B2"
    accent_bg = "#223128"
    good_color = "#7EDAA8"
    warn_color = "#F2C14E"
    bad_color = "#FF6B6B"
    reset_bg = "#7A1010"

    page.bgcolor = bg_color

    # Exact Diet Data from your sheets
    diet_data = [
        {"id": "milk", "name": "MILK PORTION", "limit": 2, "options": ["1 cup Skimmed / 2% Milk", "1 cup Fat-free / Low-fat Yoghurt"]},
        {"id": "fat", "name": "FAT PORTION", "limit": 4, "options": ["1 tsp. Soft Margarine", "2 tsp. Extra Lite Margarine", "1 tsp. Oil", "1 ½ tbsp. Low-fat Mayonnaise", "1 ½ tsp. Peanut Butter", "¼ Avocado Pear", "2 tbsp. Flax/Pumpkin/Sunflower/Sesame seeds", "6-10 Nuts (Almonds, Pecans, Walnuts)"]},
        {"id": "fruit", "name": "FRUIT PORTION", "limit": 2, "options": ["1 Medium (tennis ball) or 2 Small fresh fruit", "½ Large Banana", "½ Large Grapefruit", "17 Small Grapes", "¾ cup Pineapple", "1 ¼ cup Strawberries", "½ cup Fresh Chopped Fruit", "2-4 Dried Fruit", "½ cup Unsweetened Juice"]},
        {"id": "veg", "name": "VEGETABLE PORTION", "limit": 3, "options": ["1 cup Raw Vegetables (Lettuce/Baby Spinach = FREE)", "½ cup Cooked Vegetables", "½ cup Vegetable Juice"]},
        {"id": "starch", "name": "STARCH PORTION", "limit": 8, "options": ["1 Slice Brown Low GI Bread", "½ Muffin / Hotdog Bun / Hamburger Roll", "½ (15cm) Wholewheat Pita", "1 Small Roll", "1 Wholewheat Tortilla (15-19cm)", "½ cup Cooked Porridge (Oats, Pronutro)", "½ cup High Fibre Cereal (All Bran)", "¼ cup Low GI Muesli", "2 Brown Rice Cakes / 3 Provita Biscuits", "1/3 cup Cooked Rice / Pasta / Samp", "½ cup Cooked Lentils / Beans", "1/3 cup Hummus", "20g Pretzels / 3 cups Popcorn", "1 Medium Potato / ½ cup Mashed", "1 Small Sweet Potato", "1 cup Butternut / Pumpkin / Squash", "½ cup Green Peas", "¼ cup Corn / 1 Med Corn on Cob"]},
        {"id": "meat", "name": "MEAT PORTION", "limit": 6, "options": ["30g Lean Meat / Chicken (No Skin)", "45g Tuna / Fish / Salmon / Sardines", "2 tbsp. Low-fat Cottage Cheese", "2 Low-fat Cheese Wedges", "4 tsp. Low-fat Cheese Spread", "1 Egg"]}
    ]

    # App tracking state
    counts = {item["id"]: 0 for item in diet_data}
    count_texts = {}
    status_texts = {}
    STORAGE_KEY = "diet_tracker_counts"
    content_width = 360

    def set_layout_width():
        nonlocal content_width
        if page.width is None:
            content_width = 360
            return
        # Keep a readable max width while fitting narrow devices like S23 FE.
        content_width = max(280, min(430, int(page.width - 24)))

    async def persist_counts():
        await page.shared_preferences.set(STORAGE_KEY, json.dumps(counts))

    async def load_counts():
        saved = await page.shared_preferences.get(STORAGE_KEY)
        if not saved:
            return
        try:
            parsed = json.loads(saved)
            if not isinstance(parsed, dict):
                return
            valid_ids = {item["id"] for item in diet_data}
            for key, value in parsed.items():
                if key in valid_ids and isinstance(value, int) and value >= 0:
                    counts[key] = value
        except (ValueError, TypeError):
            # Ignore invalid/corrupted stored values.
            return

    def update_ui(category_id):
        current = counts[category_id]
        limit = next(item["limit"] for item in diet_data if item["id"] == category_id)
        remaining = limit - current
        
        count_texts[category_id].value = str(current)
        
        status = status_texts[category_id]
        if remaining > 0:
            status.value = f"{remaining} Left"
            status.color = good_color
        elif remaining == 0:
            status.value = "Goal Met! ✓"
            status.color = warn_color
        else:
            status.value = f"{abs(remaining)} Over ⚠️"
            status.color = bad_color
        page.update()

    def make_increment_callback(category_id, delta):
        async def callback(e):
            counts[category_id] = max(0, counts[category_id] + delta)
            await persist_counts()
            update_ui(category_id)
        return callback

    async def reset_all(e):
        for k in counts:
            counts[k] = 0
            update_ui(k)
        await page.shared_preferences.remove(STORAGE_KEY)

    def on_resize(e):
        set_layout_width()
        header.width = content_width
        cards_list.width = content_width
        page.update()

    # UI Design
    header = ft.Container(
        content=ft.Column([
            ft.Text("DietTime", size=22, weight=ft.FontWeight.BOLD, color="#E6FFF2"),
            ft.Text("Python Mobile Exchange App", size=13, color=muted_text)
        ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
        bgcolor="#173326", padding=15, border_radius=12, width=content_width
    )

    reset_btn = ft.ElevatedButton(
        "Reset Day", icon=ft.Icons.REFRESH, on_click=reset_all,
        style=ft.ButtonStyle(color="#FFFFFF", bgcolor=reset_bg)
    )

    cards_list = ft.Column(spacing=12, width=content_width)

    for item in diet_data:
        cat_id = item["id"]
        count_texts[cat_id] = ft.Text("0", size=18, weight=ft.FontWeight.BOLD, width=30, text_align=ft.TextAlign.CENTER, color="#EAF8F0")
        status_texts[cat_id] = ft.Text(f"{item['limit']} Left", size=14, weight=ft.FontWeight.W_600, color=good_color)

        options_view = ft.Column(
            [ft.Text(f"• {opt}", size=12, color=muted_text) for opt in item["options"]],
            visible=False, spacing=3
        )

        def make_toggle(target_view):
            return lambda e: [setattr(target_view, "visible", not target_view.visible), page.update()]

        card = ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Text(item["name"], size=15, weight=ft.FontWeight.BOLD, color=primary_color),
                    ft.Container(
                        content=ft.Text(f"Target: {item['limit']}", size=11, color=primary_color, weight=ft.FontWeight.BOLD),
                        bgcolor=accent_bg, padding=5, border_radius=6
                    )
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Divider(color=card_border, height=1),
                ft.Row([
                    status_texts[cat_id],
                    ft.Row([
                        ft.IconButton(ft.Icons.REMOVE_CIRCLE, icon_color=secondary_color, on_click=make_increment_callback(cat_id, -1)),
                        count_texts[cat_id],
                        ft.IconButton(ft.Icons.ADD_CIRCLE, icon_color=primary_color, on_click=make_increment_callback(cat_id, 1)),
                    ], spacing=2)
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.TextButton("View Food Options", on_click=make_toggle(options_view), style=ft.ButtonStyle(color=secondary_color)),
                options_view
            ], spacing=8),
            bgcolor=card_bg, padding=12, border_radius=10, border=ft.Border.all(1, card_border)
        )
        cards_list.controls.append(card)

    set_layout_width()
    header.width = content_width
    cards_list.width = content_width
    await load_counts()
    for category_id in counts:
        update_ui(category_id)

    page.on_resized = on_resize
    page.add(header, reset_btn, cards_list)

if __name__ == "__main__":
    ft.run(main)