from treks.models import Trek


def menu_treks(request):
    """Makes the treks available to every template, for the Trekking menu in the header."""
    return {"menu_treks": Trek.objects.order_by("region", "name")}
