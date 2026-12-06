import tempfile

from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.core.management import call_command
from django.test import override_settings
from rest_framework.test import APITestCase

from treks.models import Trek, TrekDay, Wishlist

from .models import FAQ, ContactMessage

User = get_user_model()


class PageTests(APITestCase):
    def setUp(self):
        cache.clear()
        self.user = User.objects.create_user("hiker", password="pass12345")
        self.other = User.objects.create_user("other", password="pass12345")
        self.trek = Trek.objects.create(
            name="Poon Hill Trek", region="Annapurna", difficulty="easy", duration_days=4,
            max_altitude_m=3210, best_season="Oct", description="Short trek.",
            price_usd=350, packing_list="Boots\nJacket",
        )

    def test_about_page_loads(self):
        self.assertContains(self.client.get("/about/"), "Helping you choose the right trail")

    def test_header_shows_top_bar_social_links_and_trek_menu(self):
        response = self.client.get("/about/")
        for text in ["Company Reg. No: ---", "https://www.facebook.com/ipdka.dkr",
                     "https://www.instagram.com/kitsune_hades/", "Annapurna Region", "4 Days"]:
            self.assertContains(response, text)

    def test_contact_form_saves_message(self):
        data = {"name": "Sita", "email": "sita@example.com", "subject": "Hi", "message": "A question"}
        response = self.client.post("/contact/", data)
        self.assertRedirects(response, "/contact/?sent=1")
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_contact_form_rejects_bad_email(self):
        data = {"name": "Sita", "email": "wrong", "subject": "Hi", "message": "A question"}
        self.assertEqual(self.client.post("/contact/", data).status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_faq_page_shows_questions(self):
        FAQ.objects.create(question="Is it cold?", answer="Sometimes.")
        self.assertContains(self.client.get("/faq/"), "Is it cold?")

    def test_trek_page_shows_itinerary_cost_and_packing(self):
        TrekDay.objects.create(trek=self.trek, day_number=1, title="Walk to Ghorepani")
        response = self.client.get("/treks/poon-hill-trek/")
        for text in ["Walk to Ghorepani", "US$350", "Boots", "Jacket"]:
            self.assertContains(response, text)

    def test_wishlist_needs_login(self):
        self.assertEqual(self.client.get("/api/v1/wishlist/").status_code, 401)

    def test_wishlist_add_once_and_private(self):
        self.client.force_authenticate(self.user)
        self.assertEqual(self.client.post("/api/v1/wishlist/", {"trek": "poon-hill-trek"}).status_code, 201)
        self.assertEqual(self.client.post("/api/v1/wishlist/", {"trek": "poon-hill-trek"}).status_code, 400)
        item = Wishlist.objects.get()
        self.client.force_authenticate(self.other)
        self.assertEqual(self.client.get("/api/v1/wishlist/").data, [])
        self.assertEqual(self.client.delete(f"/api/v1/wishlist/{item.id}/").status_code, 404)
        self.client.force_authenticate(self.user)
        self.assertEqual(self.client.delete(f"/api/v1/wishlist/{item.id}/").status_code, 204)


@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class SeedTests(APITestCase):
    def test_seed_can_run_twice(self):
        call_command("seed", verbosity=0)
        days = TrekDay.objects.count()
        call_command("seed", verbosity=0)
        self.assertEqual(TrekDay.objects.count(), days)
        for trek in Trek.objects.all():
            self.assertEqual(trek.days.count(), trek.duration_days, trek.name)
