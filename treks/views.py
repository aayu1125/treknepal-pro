from django.db.models import Avg, Count, FloatField
from django.db.models.functions import Coalesce
from rest_framework import mixins, status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response

from .models import Review, Trek, Wishlist
from .permissions import IsOwnerOrReadOnly, IsStaffOrReadOnly
from .serializers import ReviewSerializer, TrekSerializer, WishlistSerializer


class TrekViewSet(viewsets.ModelViewSet):
    """List, view and manage treks. Staff write; everyone reads."""

    serializer_class = TrekSerializer
    permission_classes = [IsStaffOrReadOnly]
    lookup_field = "slug"
    filterset_fields = ["region", "difficulty"]  
    search_fields = ["name", "region", "description"]
    ordering_fields = ["average_rating", "review_count", "duration_days", "max_altitude_m", "name"]

    def get_queryset(self):
        
        return Trek.objects.annotate(
            average_rating=Coalesce(Avg("reviews__rating"), 0.0, output_field=FloatField()),
            review_count=Count("reviews"),
        ).order_by("name")

    @action(detail=False, methods=["get"], pagination_class=None, filter_backends=[])
    def regions(self, request):
        """GET: the distinct regions that have treks (used by the filter dropdown)."""
        names = Trek.objects.order_by("region").values_list("region", flat=True).distinct()
        return Response(list(names))

    @action(detail=True, methods=["get", "post"], permission_classes=[IsAuthenticatedOrReadOnly],
            serializer_class=ReviewSerializer)
    def reviews(self, request, slug=None):
        """GET: reviews for this trek. POST: add my review (one per trek)."""
        trek = self.get_object()

        if request.method == "GET":
            page = self.paginate_queryset(trek.reviews.select_related("user"))
            return self.get_paginated_response(ReviewSerializer(page, many=True).data)

        if Review.objects.filter(trek=trek, user=request.user).exists():
            return Response(
                {"detail": "You have already reviewed this trek."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        serializer = ReviewSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(trek=trek, user=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class ReviewViewSet(
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet,
):
    """Edit or delete a single review. Only its owner (or staff) may do so."""

    queryset = Review.objects.select_related("user")
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]


class WishlistViewSet(viewsets.ModelViewSet):
    """My saved treks. A logged-in user only sees and changes their own list."""

    serializer_class = WishlistSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = None
    filter_backends = []
    http_method_names = ["get", "post", "delete", "head", "options"]

    def get_queryset(self):
        if getattr(self, "swagger_fake_view", False):  # Swagger has no logged-in user
            return Wishlist.objects.none()
        return Wishlist.objects.filter(user=self.request.user).select_related("trek")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
