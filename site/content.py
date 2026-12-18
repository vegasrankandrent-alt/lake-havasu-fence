"""All site copy lives here. Edit text, services and cities in this file, then run build.py.

PLACEHOLDERS to replace before going live (build.py warns while any are left):
  PHONE / PHONE_TEL  -> the call-tracking number that forwards to the renter
  EMAIL              -> inbox for the domain
  FORM_KEY           -> Web3Forms access key for that inbox
  DOMAIN / STAGING   -> set in build.py (STAGING_URL / PROD_URL)
  ROC_LICENSE        -> the renter's Arizona ROC license number (see README)
"""

BRAND = "Lake Havasu Fence"
LOGO_MARK = "LH"
LOGO_A, LOGO_B = "Lake Havasu", "Fence"
TRADE = "fence and block wall"          # used in running text: "your local {TRADE} company"
PHONE = "(928) 589-4246"
PHONE_TEL = "+19285894246"
EMAIL = "admin@lakehavasufence.com"
# Quote forms are sent by Web3Forms (web3forms.com) to admin@lakehavasufence.com (forwards to vegas.rankandrent@gmail.com).
FORM_KEY = "337c2bfe-259c-4fb1-975b-018914cc1164"
ROC_LICENSE = ""                        # e.g. "ROC 123456" once a licensed renter is in place
HOURS = "Mon–Sat 7:00am–5:00pm"
HOURS_SCHEMA = ["Mo-Sa 07:00-17:00"]
STREET = "60 Acoma Blvd #1610"
ZIP = "86403"
CITY, STATE, STATE_NAME = "Lake Havasu City", "AZ", "Arizona"
HOME_ZIPS = "86403, 86404, 86406"
GEO = (34.4839, -114.3225)
REGION = "the Lake Havasu area and western Mohave County"
COUNTY = "Mohave County"

# Pexels photo IDs (free to use, hotlinked from images.pexels.com). Swap in real job photos later.
IMG = {
    "hero": (8527366, "Lake and desert mountains under a blue sky"),
    "fence": (11903184, "Backyard with a wooden privacy fence along the property line"),
    "install": (8677183, "White wood rail fence along a grassy yard"),
    "wall": (11341077, "Gray concrete block wall"),
    "iron": (14747824, "Black wrought iron fence with spear-top pickets"),
    "gate": (10643339, "Wrought iron driveway gate"),
    "pool": (19130824, "Metal pool fence beside a swimming pool"),
    "vinyl": (9735388, "White fence in a sunny backyard"),
    "repair": (8447789, "Carpenter repairing a wooden fence with a hammer"),
    "parker": (19728568, "Colorado River and mountains near Parker, Arizona"),
    "river": (33677696, "Red rock cliffs along the Colorado River"),
    "desert": (11757129, "Desert homes with mountains in the background"),
}

SERVICES = [
    {
        "slug": "fence-installation",
        "name": "Fence Installation",
        "short": "New fences for backyards, side yards and property lines, built for desert sun and wind.",
        "kw": "fence installation in Lake Havasu City, AZ",
        "title": "Fence Installation Lake Havasu City AZ | Free Estimates",
        "meta": "Need a new fence in Lake Havasu City? Block, wrought iron, vinyl and wood fences installed for desert heat and wind. Call {PHONE} for a free estimate.",
        "art": "install",
        "intro": [
            "A good fence gives you privacy, keeps pets and kids in, and makes a lot look finished. We install fences for homes, rentals and vacation properties across Lake Havasu City, from short side-yard runs to full perimeter fences on larger lots.",
            "Lake Havasu summers regularly top 110°F, and the sun is hard on materials that hold up fine elsewhere. We'll walk you through what lasts here, including block, wrought iron, vinyl and wood, so you get a fence that still looks good years from now.",
        ],
        "signs": ["New home or empty backyard", "Old fence that's faded, warped or falling apart", "Pets or kids getting out", "Neighbors too close for comfort", "Getting a rental or vacation home ready", "Selling and want better curb appeal"],
        "includes": ["On-site measurement and free estimate", "Help choosing the right material", "Property line and HOA guidance", "Post setting in concrete", "Gates, latches and hardware", "Old fence removal and haul-away"],
        "faqs": [
            ("What type of fence lasts best in Lake Havasu?", "Block walls and powder-coated wrought iron hold up best to the heat and sun. Vinyl rated for high UV is a good lower-maintenance option. Wood can work, but it needs regular sealing here."),
            ("Do I need a permit for a fence in Lake Havasu City?", "It depends on the height, location and type of fence or wall. We'll check the current city requirements and any HOA rules for your property before we build."),
            ("How long does a fence installation take?", "Most residential fences take a few days once materials are on site. Concrete footings need time to cure, and we'll give you a timeline with your estimate."),
        ],
    },
    {
        "slug": "block-walls",
        "name": "Block Walls",
        "short": "CMU block walls for privacy, security and property lines, with stucco, cap and color options.",
        "kw": "block wall construction in Lake Havasu City, AZ",
        "title": "Block Wall Contractor Lake Havasu City AZ | Free Estimates",
        "meta": "Block walls for privacy and property lines in Lake Havasu City, AZ. Stucco, caps, pilasters and gate openings. Call {PHONE} for a free estimate.",
        "art": "wall",
        "intro": [
            "Block walls are the standard backyard fence in much of Arizona for good reason. They don't rot, warp or fade, they block wind and dust, and they give you real privacy. We build new block walls, extend existing ones and add openings for gates.",
            "Every wall starts with a proper footing and rebar, which matters on Lake Havasu's sloped lots and in desert soil. You can finish the wall with stucco and paint to match your home, add caps and pilasters, or combine block with wrought iron to keep a view of the lake or the mountains.",
        ],
        "signs": ["You want privacy that lasts for decades", "Wind and dust blowing into the yard", "Replacing a worn-out wood or chain link fence", "Extending a wall or raising its height", "Adding a gate opening to an existing wall", "Defining a property line on a new lot"],
        "includes": ["Footings and rebar", "CMU block in standard and split-face", "Stucco and paint to match your home", "Caps, pilasters and columns", "Block-and-iron view walls", "Gate openings and RV gate openings"],
        "faqs": [
            ("How much does a block wall cost?", "Price depends on length, height, footing depth, block style and finish. We measure on site and give you a written estimate, so you know the cost before work starts."),
            ("Can you add on to my existing block wall?", "Yes. We can extend a wall, match the block and finish as closely as possible, or cut in a new gate opening."),
            ("Can a block wall go on a slope?", "Yes. On sloped lots we step the footing and wall so it stays level and strong. Taller or retaining walls may need engineering, and we'll tell you if yours does."),
        ],
    },
    {
        "slug": "wrought-iron-fencing",
        "name": "Wrought Iron Fencing",
        "short": "Ornamental iron fences and view fencing that keep your yard secure without blocking the view.",
        "kw": "wrought iron fencing in Lake Havasu City, AZ",
        "title": "Wrought Iron Fence Lake Havasu City AZ | View Fencing",
        "meta": "Wrought iron and steel view fencing in Lake Havasu City, AZ. Secure, low-maintenance and built to keep your view. Call {PHONE} for a free estimate.",
        "art": "iron",
        "intro": [
            "Wrought iron fencing gives you security without blocking the lake, mountain or desert views. It's a popular choice for front yards, backyard view walls, courtyards and pool areas around Lake Havasu City.",
            "We build and install iron and steel fencing in standard and decorative designs, including iron panels set on top of a block wall. A good primer and powder-coat or paint finish helps keep rust and sun fade away.",
        ],
        "signs": ["You want security without losing the view", "Adding a view section to a block wall", "Front yard or courtyard enclosure", "Replacing rusted or damaged iron", "Matching an existing iron fence", "Pool area enclosure"],
        "includes": ["Iron and steel fence panels", "Iron on top of block walls", "Decorative pickets, finials and scrolls", "Matching walk gates", "Rust treatment and repainting", "Repairs and section replacement"],
        "faqs": [
            ("Will wrought iron rust in Lake Havasu?", "Our dry climate is easy on iron compared with humid areas, but sprinklers and pool water can still cause rust. A good finish and an occasional touch-up keep it looking new."),
            ("Can you put iron on top of my block wall?", "Yes. Iron view sections on a block base are one of the most common upgrades we do. They add height and security while keeping the view."),
            ("Do you repair existing iron fences?", "Yes. We fix bent or broken pickets, re-weld loose sections, treat rust and repaint."),
        ],
    },
    {
        "slug": "gates",
        "name": "Driveway & Side Gates",
        "short": "Walk gates, double driveway gates and RV gates, built to swing right and stay level.",
        "kw": "gate installation in Lake Havasu City, AZ",
        "title": "Gate Installation Lake Havasu City AZ | Driveway & RV Gates",
        "meta": "Walk gates, driveway gates and RV gates in Lake Havasu City, AZ. Iron, steel and vinyl gates that swing true. Call {PHONE} for a free estimate.",
        "art": "gate",
        "intro": [
            "Lake Havasu is a boat and RV town, and a lot of homeowners need a wide gate that's easy to open. We build and install RV gates, double driveway gates, rolling gates and side-yard walk gates in iron, steel and vinyl.",
            "A gate is only as good as its posts and hinges. We set strong posts, use heavy-duty hinges and latches, and hang every gate so it swings freely and closes square.",
        ],
        "signs": ["You need RV or boat access to the side yard", "Gate drags, sags or won't latch", "Adding a gate opening to a wall", "Upgrading to a decorative driveway gate", "Pool gate that won't self-close", "Replacing a rusted or broken gate"],
        "includes": ["RV and boat gates", "Double swing driveway gates", "Rolling and cantilever gates", "Side-yard walk gates", "Self-closing pool gates", "Hinges, latches and locks"],
        "faqs": [
            ("How wide should an RV gate be?", "It depends on your RV or boat trailer and how tight the turn is from the street. We measure your access and recommend a width that gives you room to spare."),
            ("Can you automate my driveway gate?", "Many gates can be set up for an opener. Openers need power and sometimes an electrician, so we'll tell you what your gate needs."),
            ("My gate sags. Can it be fixed?", "Usually. A loose post, weak hinges or a frame without enough bracing is the common cause. We find it and fix it."),
        ],
    },
    {
        "slug": "pool-fencing",
        "name": "Pool Fencing",
        "short": "Pool barrier fences and self-closing gates that keep kids safe and look good doing it.",
        "kw": "pool fencing in Lake Havasu City, AZ",
        "title": "Pool Fence Lake Havasu City AZ | Pool Barriers & Gates",
        "meta": "Pool fences and self-closing pool gates in Lake Havasu City, AZ. Iron, aluminum and mesh pool barriers. Call {PHONE} for a free estimate.",
        "art": "pool",
        "intro": [
            "A pool is one of the best parts of living in Lake Havasu, and a proper barrier keeps young children from getting to the water when no one is watching. We install pool fences in iron, aluminum and removable mesh, with self-closing, self-latching gates.",
            "Pool barrier rules cover things like fence height, gaps and gate hardware. We'll check the current Lake Havasu City and Arizona requirements for your property, and build a fence designed to meet them.",
        ],
        "signs": ["New pool or spa", "Buying or selling a home with a pool", "Grandkids or young children visiting", "Short-term rental with a pool", "Old pool fence that's damaged or loose", "Pool gate that doesn't close and latch on its own"],
        "includes": ["Iron and aluminum pool fencing", "Removable mesh pool fencing", "Self-closing, self-latching gates", "Gate hardware upgrades", "Pool fence repairs", "Fencing around spas and water features"],
        "faqs": [
            ("Is a pool fence required in Lake Havasu City?", "Arizona and many cities have pool barrier requirements, and they can depend on when the pool was built and who lives in the home. We'll check what applies to your property before we build."),
            ("What's the difference between iron and mesh pool fencing?", "Iron and aluminum fences are permanent and match the rest of your yard. Mesh fencing can be removed when you don't need it and keeps the view open."),
            ("Can you fix a pool gate that won't latch?", "Yes. We adjust or replace hinges, springs and latches so the gate closes and latches on its own every time."),
        ],
    },
    {
        "slug": "vinyl-fencing",
        "name": "Vinyl Fencing",
        "short": "Low-maintenance vinyl privacy and picket fences rated for strong desert UV.",
        "kw": "vinyl fence installation in Lake Havasu City, AZ",
        "title": "Vinyl Fence Installation Lake Havasu City AZ | Privacy Fence",
        "meta": "Vinyl privacy, semi-privacy and picket fences in Lake Havasu City, AZ. No painting, no rot, UV-rated. Call {PHONE} for a free estimate.",
        "art": "vinyl",
        "intro": [
            "Vinyl fencing gives you a clean, finished look with almost no maintenance. It won't rot, splinter or need paint, and a quick rinse keeps it looking new. It's a good fit for side yards, backyards, pool equipment areas and trash can enclosures.",
            "Not all vinyl handles Arizona sun the same way. We use vinyl rated for high UV and set posts deep in concrete, so the fence stays straight in Lake Havasu's wind.",
        ],
        "signs": ["You want privacy without the upkeep of wood", "Tired of painting or staining", "Side yard or equipment enclosure", "HOA requires a clean, uniform look", "Replacing an old wood fence", "Short-term rental that needs to look sharp"],
        "includes": ["Vinyl privacy fences", "Semi-privacy and picket styles", "Matching vinyl gates", "Equipment and trash can enclosures", "UV-rated materials", "Old fence removal"],
        "faqs": [
            ("Does vinyl fencing hold up in the Arizona heat?", "Good-quality, UV-rated vinyl holds up well. Cheaper vinyl can yellow or get brittle, so material choice matters here."),
            ("What colors are available?", "White, tan and other light colors are common. Lighter colors stay cooler and hold up better in strong sun."),
            ("Is vinyl cheaper than a block wall?", "Often, yes, especially for longer runs. We can price both so you can compare."),
        ],
    },
    {
        "slug": "fence-repair",
        "name": "Fence & Wall Repair",
        "short": "Leaning fences, cracked block walls, broken gates and storm damage fixed fast.",
        "kw": "fence and wall repair in Lake Havasu City, AZ",
        "title": "Fence Repair Lake Havasu City AZ | Block Wall & Gate Repair",
        "meta": "Leaning fence, cracked block wall or broken gate? Fence and wall repair in Lake Havasu City, AZ, including storm damage. Call {PHONE}.",
        "art": "repair",
        "intro": [
            "Monsoon storms and strong wind can knock down fence panels, loosen posts and crack walls. We repair wood, vinyl, chain link and iron fences, fix cracked or leaning block walls and get gates swinging and latching again.",
            "If a repair won't last, we'll tell you, and we'll give you a price for repair and for replacement so you can choose.",
        ],
        "signs": ["Fence leaning or blown over after a storm", "Cracked or leaning block wall", "Gate that sags, drags or won't latch", "Broken or missing boards and pickets", "Rusted iron sections", "Damage from a vehicle or fallen tree"],
        "includes": ["Post repair and replacement", "Panel, board and picket replacement", "Block wall crack repair and restucco", "Gate rehanging and hardware", "Iron welding and rust repair", "Storm damage repairs"],
        "faqs": [
            ("Can you repair a cracked block wall?", "Small cracks can usually be repaired and restuccoed. A wall that's leaning or has a failing footing may need a section rebuilt, and we'll show you why."),
            ("Do you handle storm damage?", "Yes. We secure the yard first if needed and then repair or replace what was damaged. We can also give you photos and an estimate for your insurance claim."),
            ("Should I repair or replace my fence?", "If the posts are solid, repair is often the better value. If posts are rotting or the fence is near the end of its life, replacement usually makes more sense."),
        ],
    },
]

CITIES = [
    {
        "slug": "desert-hills-az", "name": "Desert Hills", "zips": "86406", "dir": "just south of Lake Havasu City along Highway 95",
        "roads": "Highway 95 and the roads off Desert Hills Dr",
        "spots": "the larger lots and custom homes south of town",
        "art": "desert",
        "local": "Desert Hills properties tend to be larger, with more open desert around them. Perimeter block walls, RV gates and wrought iron view fencing are common projects here.",
    },
    {
        "slug": "parker-az", "name": "Parker", "zips": "85344", "dir": "south of Lake Havasu City along Highway 95 and the Colorado River",
        "roads": "Highway 95 and the Parker Strip",
        "spots": "homes in town and riverfront properties along the Parker Strip",
        "art": "parker",
        "local": "Riverfront homes along the Parker Strip often want security without blocking the river view, which makes wrought iron and block-and-iron view walls a popular choice. In town, privacy fences and gate repairs are common calls.",
    },
    {
        "slug": "golden-shores-az", "name": "Golden Shores", "zips": "86436", "dir": "north of Lake Havasu City near Topock and I-40",
        "roads": "Highway 95, I-40 and the Oatman Topock Hwy",
        "spots": "homes in Golden Shores and Topock near the Colorado River",
        "art": "river",
        "local": "Many homes in Golden Shores and Topock have room for boats and RVs, so wide gates and perimeter fencing are frequent requests, along with storm damage repairs after monsoon season.",
    },
]

# Blog posts. Each post: slug, title (H1), seo (title tag), meta, date (ISO), img (IMG key), summary, sections [(h2, [paragraphs])], links [(service slug, anchor)].
BLOG = [
    {
        "slug": "best-fence-material-lake-havasu",
        "title": "Block Wall, Wrought Iron or Vinyl: Which Fence Lasts in Lake Havasu?",
        "seo": "Best Fence Material for Lake Havasu Heat | Block, Iron or Vinyl",
        "meta": "Block walls, wrought iron, vinyl and wood compared for Lake Havasu sun, heat and monsoon wind, so you can pick a fence that lasts.",
        "date": "2026-12-17",
        "img": "wall",
        "summary": "How the most common fence materials hold up to Lake Havasu sun, heat and wind, and where each one makes sense.",
        "sections": [
            ("Why material matters more here", [
                "Lake Havasu City gets some of the hottest summers in the country, with strong sun nearly year-round and monsoon wind in late summer. A fence that lasts 20 years in a mild climate can fade, warp or crack much sooner here, so the material you choose has a big effect on how long your fence looks good.",
            ]),
            ("Block walls", [
                "Block walls are the most common backyard fence in Arizona. Concrete block doesn't rot, warp or fade, it blocks wind and dust, and it gives you full privacy. With stucco and paint, a block wall can match your house.",
                "The trade-off is cost and time. Block walls usually cost more per foot than vinyl or wood and take longer to build, because they need a proper footing and rebar.",
            ]),
            ("Wrought iron and steel", [
                "Iron fencing keeps the view open, which matters a lot in a lake and mountain town. It's very strong and, in our dry climate, rusts much more slowly than in humid places. Sprinklers and pool water are the main things to watch.",
                "Iron gives you security but not privacy. Many homeowners combine it with block, using a block base with iron on top, or block on the sides with an iron view section facing the lake or desert.",
            ]),
            ("Vinyl", [
                "Vinyl is low maintenance: no painting, no rot, and a quick rinse keeps it clean. The key in Lake Havasu is to use vinyl rated for high UV. Cheaper vinyl can yellow or turn brittle in strong sun. Lighter colors also stay cooler and hold up better.",
            ]),
            ("Wood", [
                "Wood is the lowest upfront cost and looks warm and natural, but the desert is hard on it. Expect to seal or stain it regularly, and expect boards to dry out and gap over time. It can still be a good choice for short runs or a budget project.",
            ]),
            ("The short version", [
                "For a fence that lasts for decades with almost no upkeep, choose block. For security with a view, choose iron or block and iron. For a lower-cost, low-maintenance privacy fence, choose UV-rated vinyl. If you're not sure, we can price two options side by side at your free estimate.",
            ]),
        ],
        "links": [("block-walls", "block walls"), ("wrought-iron-fencing", "wrought iron fencing"), ("vinyl-fencing", "vinyl fencing")],
    },
    {
        "slug": "rv-gate-size-guide",
        "title": "How Wide Should an RV Gate Be? A Guide for Lake Havasu Homeowners",
        "seo": "How Wide Should an RV Gate Be? | Lake Havasu RV Gate Guide",
        "meta": "Planning an RV or boat gate in Lake Havasu City? How to size the opening, pick a gate style and avoid the most common RV gate mistakes.",
        "date": "2026-12-17",
        "img": "gate",
        "summary": "How to size an RV or boat gate, the gate styles that work best, and the mistakes to avoid.",
        "sections": [
            ("Start with your rig and your turn", [
                "Lake Havasu is a boat and RV town, and a side-yard gate is often the only way to park them at home. The width you need depends on two things: how wide your RV or trailer is, and how sharp the turn is from the street or driveway into the gate.",
                "A straight pull-in needs much less room than a tight turn. If you have to swing in from a narrow street or around a mailbox or tree, plan for a wider opening than the vehicle itself, because the corners of a long trailer cut inside the turn.",
            ]),
            ("Measure before you build", [
                "Measure the widest point of your RV or trailer, including mirrors and fenders. Then walk the path from the street to the gate and look for anything that narrows it: curbs, landscaping, utility boxes or the corner of the house. Leave room to spare so you're not backing in an inch at a time.",
                "Also check height if the gate has an arch or anything overhead, and check the ground. A side yard that slopes or has loose gravel may need some grading or a concrete or paver pad.",
            ]),
            ("Gate styles", [
                "Double swing gates are the most common choice. Each side is shorter and lighter than one big gate, so the posts and hinges carry less weight. You need clear space for the gates to swing open.",
                "Rolling or cantilever gates slide along the wall instead of swinging, which helps when there's no room to swing or the driveway slopes. They cost more but are easier to open on a windy day.",
            ]),
            ("Common mistakes", [
                "The biggest mistakes are an opening that's just barely wide enough, posts that aren't set deep enough for the gate's weight, and light hinges that let the gate sag within a year. A heavy gate needs heavy posts and hardware.",
                "If you're adding a gate to an existing block wall, the opening needs proper end columns so the wall stays strong where it's cut.",
            ]),
        ],
        "links": [("gates", "RV and driveway gates"), ("block-walls", "block wall gate openings")],
    },
    {
        "slug": "monsoon-fence-checklist",
        "title": "Monsoon Fence Checklist: Get Your Fence Ready for Storm Season",
        "seo": "Monsoon Fence Checklist | Prep Your Fence for Storm Season",
        "meta": "A simple pre-monsoon checklist for Lake Havasu fences, walls and gates, plus what to do if your fence is damaged in a storm.",
        "date": "2026-12-17",
        "img": "repair",
        "summary": "What to check on your fence, wall and gates before storm season, and what to do after a storm.",
        "sections": [
            ("Why monsoon season is hard on fences", [
                "Arizona's monsoon season brings sudden wind, dust and heavy rain, usually from mid-summer into early fall. A fence acts like a sail in strong wind, and any weak post, loose panel or worn hinge is where it fails first.",
            ]),
            ("Before the storms: a quick walk-around", [
                "Push gently on each post. Any post that moves, rocks or has cracked concrete at the base is the most likely to fail.",
                "Look for loose or missing boards, pickets or panels, and for screws and brackets that have backed out.",
                "Check gates. A gate that sags, drags or doesn't latch can be torn off its hinges by wind. Make sure latches close firmly.",
                "On block walls, look for cracks that are getting wider, leaning sections and stucco pulling away. Make sure drainage weep holes aren't blocked so rain can drain through the wall.",
                "Trim trees and large shrubs near the fence, and move anything that could blow into it.",
            ]),
            ("After a storm", [
                "If a fence or wall is down or leaning, keep kids and pets away from it until it's secured. A pool fence that's damaged needs attention right away, because it's the barrier that keeps young children from the water.",
                "Take photos of the damage before anything is moved, which helps with insurance. Then get it inspected. Often only a few posts or panels need replacing, but a leaning block wall may need a section rebuilt.",
            ]),
        ],
        "links": [("fence-repair", "fence and wall repair"), ("pool-fencing", "pool fencing")],
    },
]
