from django.test import SimpleTestCase
from django.urls import reverse


class HomePageTests(SimpleTestCase):
    def test_homepage_returns_200(self):
        response = self.client.get(reverse("showrooms:home"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "home.html")
        self.assertContains(response, "Virtual Showroom")

    def test_homepage_lists_all_categories(self):
        response = self.client.get(reverse("showrooms:home"))

        for category in ("Food", "Clothing", "Handicraft"):
            self.assertContains(response, category)
