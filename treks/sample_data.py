"""Sample itineraries, costs, packing lists and questions used by `python manage.py seed`.

These are examples for the project, not real booking information.
"""

PACKING = "Broken-in trekking boots\nWarm jacket\nRain jacket\nSleeping bag\nWater bottle and purifier\nHeadlamp\nFirst-aid kit\nSunscreen and sunglasses"

PRICES = {
    "Poon Hill Trek": 350,
    "Annapurna Base Camp Trek": 750,
    "Annapurna Circuit": 1100,
    "Mardi Himal Trek": 450,
    "Everest Base Camp Trek": 1400,
    "Langtang Valley Trek": 600,
}

# One title for each day, in order.
ITINERARIES = {
    "Poon Hill Trek": [
        "Drive from Pokhara to Nayapul, walk to Tikhedhunga", "Walk to Ghorepani",
        "Sunrise at Poon Hill, walk to Ghandruk", "Walk down and drive back to Pokhara"],
    "Annapurna Base Camp Trek": [
        "Drive from Pokhara and walk to Ghandruk", "Walk to Chhomrong", "Walk to Bamboo", "Walk to Deurali",
        "Walk to Machhapuchhre Base Camp", "Visit Annapurna Base Camp and return to Deurali",
        "Walk to Bamboo", "Walk to Chhomrong", "Walk to Jhinu Danda", "Walk out and drive to Pokhara"],
    "Annapurna Circuit": [
        "Drive to the trail head near Besisahar", "Walk to Dharapani", "Walk to Chame", "Walk to Pisang",
        "Walk to Manang", "Rest and acclimatise in Manang", "Walk to Yak Kharka", "Walk to Thorong Phedi",
        "Cross Thorong La to Muktinath", "Walk to Kagbeni", "Walk to Marpha", "Walk to Kalopani",
        "Walk to Tatopani", "Walk to Ghorepani", "Walk down and drive to Pokhara"],
    "Mardi Himal Trek": [
        "Drive from Pokhara and walk to Forest Camp", "Walk to High Camp area", "Hike to the viewpoint and base camp area",
        "Walk down to Sidhing", "Drive back to Pokhara"],
    "Everest Base Camp Trek": [
        "Fly to Lukla and walk to Phakding", "Walk to Namche Bazaar", "Rest and acclimatise in Namche",
        "Walk to Tengboche", "Walk to Dingboche", "Rest and acclimatise in Dingboche", "Walk to Lobuche",
        "Walk to Gorak Shep and visit Everest Base Camp", "Climb Kala Patthar and walk to Pheriche",
        "Walk to Tengboche", "Walk to Namche Bazaar", "Walk to Lukla", "Fly back to Kathmandu",
        "Spare day for weather delays"],
    "Langtang Valley Trek": [
        "Drive from Kathmandu to Syabrubesi", "Walk to Lama Hotel", "Walk to Langtang village",
        "Walk to Kyanjin Gompa", "Hike Kyanjin Ri", "Walk back to Lama Hotel", "Walk to Syabrubesi and return"],
}

# Gallery photos that are already in seed_images/: (trek, file, caption)
GALLERY = [
    ("Poon Hill Trek", "blog-poon-hill-sunrise.jpg", "Sunrise on the trail"),
    ("Everest Base Camp Trek", "blog-altitude.jpg", "High on the trail"),
]

FAQS = [
    ("When is the best time to trek in Nepal?", "Spring (March to May) and autumn (October to November) are the most popular seasons."),
    ("Do I need a permit or a guide?", "Many routes need permits, and rules about guides change. Check the latest rules with the Nepal Tourism Board before you travel."),
    ("How fit do I need to be?", "For easy treks you should be comfortable walking for several hours. Harder treks need regular training beforehand."),
    ("How do I avoid altitude sickness?", "Climb slowly, take rest days and drink enough water. If symptoms get worse, go down and get medical help."),
    ("How can I review a trek?", "Log in with the account given to you, open the trek page and choose a star rating."),
]
