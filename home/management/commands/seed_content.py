import hashlib
import io

from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from django.utils import timezone
from PIL import Image, ImageDraw, ImageFilter

from about.models import AboutPage, AboutSection
from blog.models import Category, Post
from home.models import ExpertiseArea, HeroSlide, SiteSettings
from portfolio.models import Education, Highlight, PortfolioPage, Project

# Deep green + yellow, matching the site's colour theme.
PRIMARY = (14, 61, 43)
PRIMARY_LIGHT = (31, 131, 84)
ACCENT = (242, 194, 48)


def make_image(seed_text, size=(1600, 1000), bg=PRIMARY, accent=ACCENT):
    """A tasteful text-free placeholder: a soft, centered glow over a deep
    solid backdrop. Real titles are rendered as HTML on top (baking text into
    the image would double up and clash with it), and because the glow has no
    hard edges it always looks intentional no matter how `background-size:
    cover` ends up cropping it for a given viewport's aspect ratio."""
    w, h = size
    img = Image.new("RGB", size, color=bg)

    seed = int(hashlib.md5(seed_text.encode()).hexdigest(), 16)
    cx = w * 0.5 + (((seed % 100) / 100) - 0.5) * w * 0.25
    cy = h * 0.5 + (((seed // 100 % 100) / 100) - 0.5) * h * 0.25

    glow = Image.new("L", size, 0)
    gdraw = ImageDraw.Draw(glow)
    radius = min(w, h) * 0.42
    gdraw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=160)
    radius2 = radius * 0.55
    gdraw.ellipse([cx - radius2, cy - radius2, cx + radius2, cy + radius2], fill=255)
    glow = glow.filter(ImageFilter.GaussianBlur(120))

    accent_layer = Image.new("RGB", size, color=accent)
    img = Image.composite(accent_layer, img, glow.point(lambda p: int(p * 0.3)))

    # Subtle diagonal darkening for depth.
    shade = Image.new("L", size, 0)
    sdraw = ImageDraw.Draw(shade)
    sdraw.polygon([(0, 0), (w, 0), (w, h * 0.4), (0, h * 0.9)], fill=60)
    shade = shade.filter(ImageFilter.GaussianBlur(150))
    img = Image.composite(Image.new("RGB", size, (0, 0, 0)), img, shade)

    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=90)
    return ContentFile(buf.getvalue(), name=f"{slug(seed_text)}.jpg")


def slug(text):
    return "".join(c.lower() if c.isalnum() else "_" for c in text.split("\n")[0])[:40]


class Command(BaseCommand):
    help = "Seed the database with Edgar Nii Kpakpo Addo's real site content."

    def handle(self, *args, **options):
        self.seed_site_settings()
        self.seed_hero_slides()
        self.seed_expertise_areas()
        self.seed_about()
        self.seed_portfolio()
        self.seed_blog()
        self.stdout.write(self.style.SUCCESS("Content seeding complete."))

    def seed_site_settings(self):
        s = SiteSettings.load()
        s.site_name = "Edgar Nii Kpakpo"
        s.full_name = "Edgar Nii Kpakpo Addo"
        s.email = "contact@niikpakpo.com"
        s.address = "Accra, Ghana"
        # Placeholder platform links so the footer/contact icons are visible —
        # swap these for the real profile URLs from the admin. The Footer and
        # Contact page automatically hide any social icon left blank.
        s.facebook_url = "https://facebook.com"
        s.twitter_url = "https://twitter.com"
        s.instagram_url = "https://instagram.com"
        s.tiktok_url = "https://tiktok.com"
        s.linkedin_url = "https://linkedin.com"
        s.copyright_text = "All Rights Reserved."
        s.cta_heading = "Join the Vision"
        s.cta_text = (
            "Let's connect and explore opportunities for collaboration, growth, and "
            "transforming Ghana's technical education landscape together."
        )
        s.cta_button_text = "Get In Touch"
        s.cta_button_link = "/contact"
        s.save()
        self.stdout.write(self.style.SUCCESS("Site settings ready."))

    def seed_hero_slides(self):
        if HeroSlide.objects.exists():
            return
        slides = [
            (
                "Expertise, Innovation, Impact",
                "Shaping the future of Maritime and TVET industries in Ghana and beyond.",
                "Who is Edgar Nii Kpakpo",
                "/about",
            ),
            (
                "Pioneering Maritime Education",
                "Developing skilled professionals for global shipping and offshore industries.",
                "View Our Projects",
                "/portfolio",
            ),
            (
                "Driving TVET Transformation",
                "Empowering Ghana's youth with critical technical and vocational skills.",
                "Discover My Expertise",
                "/portfolio",
            ),
            (
                "Ready to Collaborate?",
                "Let's connect and build a brighter future for industry and education.",
                "Get In Touch Now",
                "/contact",
            ),
        ]
        for i, (title, description, button_text, button_link) in enumerate(slides):
            slide = HeroSlide(
                title=title,
                description=description,
                button_text=button_text,
                button_link=button_link,
                order=i,
            )
            bg = PRIMARY if i % 2 == 0 else PRIMARY_LIGHT
            slide.image.save(f"slide_{i}.jpg", make_image(title, bg=bg), save=False)
            slide.save()
        self.stdout.write(self.style.SUCCESS("Hero slides created."))

    def seed_expertise_areas(self):
        if ExpertiseArea.objects.exists():
            return
        areas = [
            (
                "Maritime Education",
                "Developing and delivering expert training programs for the next generation "
                "of maritime and oil & gas professionals.",
                "anchor",
            ),
            (
                "TVET Advancement",
                "Championing Competency-Based Training (CBT) to build a skilled, "
                "industry-ready workforce for Ghana's future.",
                "school",
            ),
            (
                "Engineering & Consulting",
                "Providing expert solutions in welding, fabrication, and asset integrity "
                "for critical industrial projects.",
                "engineering",
            ),
        ]
        for i, (title, description, icon) in enumerate(areas):
            ExpertiseArea.objects.create(title=title, description=description, icon=icon, order=i)
        self.stdout.write(self.style.SUCCESS("Areas of expertise created."))

    def seed_about(self):
        about = AboutPage.load()
        about.eyebrow = "The Edgar Biography"
        about.heading = "A Visionary in Maritime Education"
        about.intro = (
            "Discover the inspiring journey of Edgar Nii Kpakpo Addo, a distinguished "
            "Maritime Education Practitioner, Certified Engineer, and Entrepreneur. Deeply "
            "committed to his faith and family, Nii Kpakpo's mission is anchored in "
            "leveraging technical education to drive Ghana's industrialization."
        )
        about.quote = (
            "My mission is simple: make hands-on technical education the driving force "
            "of Ghana's economic transformation."
        )
        about.home_teaser = (
            "Edgar Nii Kpakpo Addo is a distinguished Maritime Education Practitioner, "
            "Certified Engineer, and Entrepreneur with a passion for shaping the future of "
            "the TVET, maritime, and oil & gas industries. With a career spanning over two "
            "decades, he bridges academic excellence with real-world impact.\n\n"
            "As a lecturer at the Regional Maritime University and a consultant for "
            "international institutions, he is a driving force behind competency-based "
            "technical and vocational training in Ghana. His mission is to make hands-on "
            "technical education the catalyst for Ghana's economic transformation."
        )
        if not about.profile_image:
            about.profile_image.save(
                "profile.jpg", make_image("Edgar Nii\nKpakpo Addo", bg=PRIMARY), save=False
            )
        about.save()

        if not about.sections.exists():
            sections = [
                (
                    "Edgar Nii Kpakpo Addo: A Career of Impact",
                    "Lecturer & Industry Leader. Currently pursuing a PhD in Material Science "
                    "and Engineering at the University of Ghana, Edgar has established himself "
                    "as a leading expert at the Regional Maritime University.\n\n"
                    "He bridges the gap between the classroom and the rig. His work involves "
                    "designing, fabricating, and maintaining engineering structures for global "
                    "giants like SMTC Global and Rig World Ghana. He believes that true economic "
                    "liberation for the youth lies in competency-based skill acquisition.",
                ),
                (
                    "Pioneering Change: TVET & Leadership",
                    "Edgar is not just an engineer; he is an advocate for systemic change. He "
                    "champions Competency-Based Training (CBT), ensuring curricula align with "
                    "evolving industry needs.\n\n"
                    "His consulting portfolio includes the setup of training centers across "
                    "Africa and Asia, proving that Ghanaian expertise has a global impact. His "
                    "leadership extends to mentorship, guiding the next generation of engineers "
                    "to embrace innovation and integrity.",
                ),
                (
                    "Academic Excellence & Professional Expertise",
                    "Edgar holds an MSc in Mechanical Engineering Technology from the University "
                    "of Education, Winneba, and a BSc in Instrumentation and Control Engineering.\n\n"
                    "He is currently a PhD Candidate in Material Science and Engineering. A "
                    "corporate member of the Council of Engineers (PE 02583) and a certified "
                    "TVET Facilitator, his academic rigor fuels his practical innovations.",
                ),
            ]
            for i, (heading, body) in enumerate(sections):
                AboutSection.objects.create(about=about, heading=heading, body=body, order=i)
        self.stdout.write(self.style.SUCCESS("About page ready."))

    def seed_portfolio(self):
        page = PortfolioPage.load()
        page.eyebrow = "Portfolio"
        page.heading = "A Career of Impact"
        page.subtitle = "Blending academic excellence with hands-on industrial innovation."
        page.experience_intro = (
            "As a Marine Engineering Lecturer and industry consultant, my work focuses on "
            "bridging the gap between theoretical knowledge and practical application. I've "
            "had the privilege of consulting for global institutions like SMTC Global, "
            "Charkin Offshore Maritime, and Rig World Ghana, contributing to the design, "
            "fabrication, and maintenance of critical engineering structures."
        )
        page.publications_text = (
            "Authored and co-authored multiple research papers published in reputable "
            "international and local journals, contributing to the body of knowledge in "
            "engineering and maritime technology."
        )
        page.publications_link_text = "View International Publications"
        page.publications_link = ""
        page.memberships_text = (
            "A dedicated corporate member of the Council of Engineers and an active member "
            "of the African Materials Research Society (AMRS-UG Chapter), contributing to "
            "professional standards."
        )
        page.save()

        if not Highlight.objects.exists():
            highlights = [
                ("Certified Engineer", "Corporate member of the Council of Engineers (PE 02583).", "verified"),
                (
                    "TVET Facilitator",
                    "Certified by COTVET Ghana to lead technical and vocational training.",
                    "school",
                ),
                (
                    "Maritime Expert",
                    "Lecturer at Regional Maritime University & industry consultant.",
                    "anchor",
                ),
            ]
            for i, (title, description, icon) in enumerate(highlights):
                Highlight.objects.create(title=title, description=description, icon=icon, order=i)

        if not Project.objects.exists():
            projects = [
                (
                    "Offshore Training Center Development",
                    Project.STATUS_COMPLETED,
                    "Played a pivotal role in the design, setup, and curriculum development for "
                    "multiple maritime and offshore training centers across Africa and Asia.",
                ),
                (
                    "TVET Curriculum Modernization",
                    Project.STATUS_ONGOING,
                    "Continuously developing and refining industry-relevant curricula that align "
                    "with the latest technological advancements and employer needs in Ghana.",
                ),
            ]
            for i, (title, status, description) in enumerate(projects):
                Project.objects.create(title=title, status=status, description=description, order=i)

        if not Education.objects.exists():
            education = [
                (
                    "PhD Candidate, Material Science and Engineering",
                    "University of Ghana, Legon",
                    "Research focus on welding, fabrication, and corrosion, with study at the "
                    "University of Pretoria.",
                ),
                ("MSc, Mechanical Engineering Technology", "University of Education, Winneba", ""),
                (
                    "BSc, Instrumentation and Control Engineering",
                    "Regent University College of Science and Technology",
                    "",
                ),
            ]
            for i, (degree, institution, details) in enumerate(education):
                Education.objects.create(
                    degree=degree, institution=institution, details=details, order=i
                )
        self.stdout.write(self.style.SUCCESS("Portfolio page ready."))

    def seed_blog(self):
        categories = {}
        for name in ["TVET", "Maritime", "Engineering"]:
            categories[name], _ = Category.objects.get_or_create(name=name)

        if Post.objects.exists():
            self.stdout.write(self.style.SUCCESS("Blog posts already present, skipping."))
            return

        published_at = timezone.make_aware(timezone.datetime(2026, 6, 6))
        posts = [
            (
                "The Future of TVET in Ghana's Economy",
                categories["TVET"],
                True,
                "A comprehensive vision for leveraging Technical and Vocational Education to "
                "drive industrialization and create sustainable jobs for the youth...",
                "<p>Edgar Nii Kpakpo Addo shares a comprehensive vision for leveraging Technical "
                "and Vocational Education and Training to drive industrialization and create "
                "sustainable jobs for the youth. The core of this vision is competency-based "
                "training that aligns directly with industry needs, ensuring graduates are not "
                "just certified, but are genuinely job-ready.</p>"
                '<p>"We must shift our focus from purely academic qualifications to practical, '
                'demonstrable skills," he argues. "That is the cornerstone of economic '
                'liberation for our nation."</p>',
            ),
            (
                "Innovations in Maritime Safety Training",
                categories["Maritime"],
                False,
                "Exploring the latest methodologies and technologies being integrated into "
                "maritime education to ensure the highest safety and competency standards.",
                "<p>Exploring the latest methodologies and technologies being integrated into "
                "maritime education to ensure the highest safety and competency standards. This "
                "includes the use of advanced simulators, virtual reality scenarios for "
                "emergency response, and updated curricula on environmental protection "
                "regulations.</p>"
                "<p>These innovations are crucial for preparing the next generation of seafarers "
                "for the complex challenges of modern shipping.</p>",
            ),
            (
                "Advancements in Welding and Fabrication",
                categories["Engineering"],
                False,
                "A deep dive into new materials and techniques that are revolutionizing the "
                "engineering sector, with a focus on sustainable and durable infrastructure.",
                "<p>A deep dive into new materials and techniques that are revolutionizing the "
                "engineering sector, with a focus on sustainable and durable infrastructure. The "
                "post discusses the importance of asset integrity and how certified "
                "professionals play a key role in maintaining critical structures in the oil & "
                "gas and maritime industries.</p>"
                "<p>Nii Kpakpo emphasizes the need for continuous professional development to "
                "keep up with these rapid advancements.</p>",
            ),
        ]
        for title, category, featured, excerpt, content in posts:
            post = Post(
                title=title,
                category=category,
                featured=featured,
                excerpt=excerpt,
                content=content,
                author="Edgar Nii Kpakpo Addo",
                published_at=published_at,
            )
            bg = PRIMARY if category.name != "Maritime" else PRIMARY_LIGHT
            post.cover_image.save(f"{slug(title)}.jpg", make_image(title, bg=bg), save=False)
            post.save()
        self.stdout.write(self.style.SUCCESS("Blog posts created."))
