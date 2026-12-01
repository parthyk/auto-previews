"""Generate static client preview pages from leads.json and template.html."""

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEMPLATE = (ROOT / "template.html").read_text(encoding="utf-8")
LEADS = json.loads((ROOT / "leads.json").read_text(encoding="utf-8"))
DOCS_DIR = ROOT / "docs"

MODE_PRESETS = {
    "US": {
        "currency": "$",
        "trustBadge1": "We Come to Your Home or Office",
        "trustBadge2": "Transparent Upfront Pricing",
        "packagesHeading": "Packages Built Around Your Vehicle",
        "packagesSub": "Every mobile visit brings professional tools, safe wash chemicals, and showroom-level attention to detail.",
        "processHeading": "How Mobile Detailing Works",
        "processSub": "Skip the waiting room. Keep your keys, stay at home or work, and walk out to a spotless vehicle.",
        "step2Text": "Our fully equipped mobile setup arrives on time at your home or workplace—zero drop-off hassle.",
        "vehicles": [
            {"label": "Sedan / Coupe", "add": 0},
            {"label": "SUV / Crossover", "add": 40},
            {"label": "Truck / 3-Row", "add": 75},
        ],
        "packages": [
            {
                "tag": "Most Popular",
                "name": "Full Interior & Exterior Reset",
                "basePrice": 219,
                "featured": False,
                "items": [
                    "Foam hand wash, wheel barrels & tire satin dressing",
                    "Deep interior vacuum, steam & stain treatment",
                    "Leather conditioning & UV-protected dash/trim",
                    "Wax sealant & streak-free glass inside and out",
                ],
            },
            {
                "tag": "Best Value",
                "name": "Deep Restoration & Paint Sealant",
                "basePrice": 379,
                "featured": True,
                "items": [
                    "Clay bar decontamination & gloss enhancement",
                    "Heavy pet hair, odor & deep upholstery extraction",
                    "6–12 month hydrophobic paint protection",
                    "Engine bay wipe-down & trim restoration",
                ],
            },
            {
                "tag": "Quick Maintenance",
                "name": "Express Wash & Interior Refresh",
                "basePrice": 119,
                "featured": False,
                "items": [
                    "pH-neutral hand wash & safe bug removal",
                    "Full cabin vacuum, wipe-down & door jambs",
                    "Crystal-clear interior & exterior windows",
                    "Completed right in your driveway in ~90 mins",
                ],
            },
        ],
    },
    "UK": {
        "currency": "£",
        "trustBadge1": "Home & Workplace Mobile Valeting",
        "trustBadge2": "Prompt, Fair Upfront Pricing",
        "packagesHeading": "Valeting Packages Built Around Your Car",
        "packagesSub": "Reliable mobile valeting at your home or workplace—whether you need a quick tidy-up, family reset, or end-of-lease clean.",
        "processHeading": "How Mobile Valeting Works",
        "processSub": "No queues at the hand car wash. Keep working or stay indoors while we restore your vehicle outside.",
        "step2Text": "We arrive promptly at your home or office driveway across Manchester with everything needed.",
        "vehicles": [
            {"label": "Hatchback / Saloon", "add": 0},
            {"label": "SUV / Estate", "add": 20},
            {"label": "4x4 / Van", "add": 35},
        ],
        "packages": [
            {
                "tag": "Most Popular",
                "name": "Full Interior & Exterior Valet",
                "basePrice": 95,
                "featured": False,
                "items": [
                    "Safe snow-foam hand wash & alloy wheel clean",
                    "Deep vacuum, mats, carpets & upholstery refresh",
                    "Dash, vents & trim dressed with matte UV finish",
                    "Spray wax protection & streak-free glass",
                ],
            },
            {
                "tag": "Best Value",
                "name": "Deep Clean & End-of-Lease Prep",
                "basePrice": 155,
                "featured": True,
                "items": [
                    "Thorough seat & carpet stain extraction",
                    "Tar, decontamination & light mark/gloss tidy-up",
                    "Deodorising interior sanitisation treatment",
                    "Ideal for family cars, lease returns & sale prep",
                ],
            },
            {
                "tag": "Quick Maintenance",
                "name": "Mini Valet & Maintenance Clean",
                "basePrice": 55,
                "featured": False,
                "items": [
                    "pH-neutral hand wash & door shuts wiped",
                    "Full cabin hoover & interior surface wipe",
                    "Tyre dressing & crystal-clear windows",
                    "Fast turnaround right outside your door",
                ],
            },
        ],
    },
}


def build() -> None:
    for lead in LEADS:
        preset = MODE_PRESETS[lead["mode"]]
        config = {
            "showPreviewBanner": True,
            "businessName": lead["businessName"],
            "cityArea": lead["cityArea"],
            "phoneDisplay": lead["phoneDisplay"],
            "phoneHref": lead["phoneHref"],
            "email": lead.get("email", ""),
            "rating": lead.get("rating", ""),
            "reviewCount": lead.get("reviewCount", ""),
            "ratingSummary": lead.get("ratingSummary", ""),
            "heroHeadline": lead["heroHeadline"],
            "heroAccent": lead["heroAccent"],
            "heroSub": lead["heroSub"],
            "reviews": lead.get("reviews", []),
            "highlights": lead.get("highlights", []),
            **preset,
        }
        rendered = TEMPLATE.replace(
            "__PAGE_TITLE__",
            html.escape(f"{lead['businessName']} — Instant Quote"),
        ).replace("__SITE_CONFIG_JSON__", json.dumps(config, ensure_ascii=False, indent=2))

        out_dir = DOCS_DIR / lead["slug"]
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(rendered, encoding="utf-8")
        print(f"https://parthyk.github.io/auto-previews/{lead['slug']}/")


if __name__ == "__main__":
    build()
