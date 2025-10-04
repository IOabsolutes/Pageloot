from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Sum
from django.shortcuts import get_object_or_404
from .models import User, Expense
from .serializers import (
    UserSerializer,
    ExpenseSerializer,
    DateRangeInputSerializer,
    CategorySummaryInputSerializer,
)


class UserViewSet(viewsets.ModelViewSet):
    """
    ViewSet for User CRUD operations.

    Supports:
    - Standard CRUD operations
    - Search by username and email
    - Ordering by any field
    """

    queryset = User.objects.all()
    serializer_class = UserSerializer
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ["username", "email"]
    ordering_fields = ["id", "username", "email"]
    ordering = ["username"]


class ExpenseViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Expense CRUD operations with custom actions.

    Supports:
    - Standard CRUD operations
    - Filtering by user, category, date range
    - Search by title
    - Ordering by any field
    - Custom actions: by-date-range, category-summary
    """

    queryset = Expense.objects.select_related("user").all()
    serializer_class = ExpenseSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ["user", "category", "date"]
    search_fields = ["title", "user__username"]
    ordering_fields = ["id", "date", "amount", "category"]
    ordering = ["-date", "-id"]

    @action(detail=False, methods=["get"], url_path="category-summary")
    def category_summary(self, request):
        """
        Calculate and return total expenses per category for a given month.

        Query Parameters:
            - user_id (required): User ID
            - year (required): Year (e.g., 2024)
            - month (required): Month (1-12)

        Example: /api/expenses/category-summary/?user_id=1&year=2024&month=10

        Performance: Uses a single optimized query with GROUP BY to calculate totals.
        """
        input_serializer = CategorySummaryInputSerializer(data=request.query_params)
        input_serializer.is_valid(raise_exception=True)
        validated_data = input_serializer.validated_data

        user = get_object_or_404(User, id=validated_data["user_id"])

        expenses_qs = Expense.objects.filter(
            user=user,
            date__year=validated_data["year"],
            date__month=validated_data["month"],
        )

        category_aggregates = expenses_qs.values("category").annotate(
            total=Sum("amount")
        )

        category_totals = {cat: 0.0 for cat, _ in Expense.CATEGORY_CHOICES}
        for item in category_aggregates:
            category_totals[item["category"]] = float(item["total"] or 0)

        grand_total = sum(category_totals.values())

        return Response(
            {
                "user": UserSerializer(user).data,
                "period": {
                    "year": validated_data["year"],
                    "month": validated_data["month"],
                },
                "summary": category_totals,
                "total": grand_total,
                "expense_count": expenses_qs.count(),
            }
        )

    @action(detail=False, methods=["get"], url_path="by-date-range")
    def by_date_range(self, request):
        """
        List expenses for a user within a specific date range.

        Query Parameters:
            - user_id (required): User ID
            - start_date (required): Start date in YYYY-MM-DD format
            - end_date (required): End date in YYYY-MM-DD format

        Example: /api/expenses/by-date-range/?user_id=1&start_date=2024-01-01&end_date=2024-12-31
        """
        input_serializer = DateRangeInputSerializer(data=request.query_params)
        input_serializer.is_valid(raise_exception=True)
        validated_data = input_serializer.validated_data  # type: ignore[unreachable]

        user = get_object_or_404(User, id=validated_data["user_id"])

        expenses = Expense.objects.filter(
            user=user,
            date__gte=validated_data["start_date"],
            date__lte=validated_data["end_date"],
        ).select_related("user")

        serializer = self.get_serializer(expenses, many=True)

        # type: ignore[unreachable]
        return Response(
            {
                "user": UserSerializer(user).data,
                "date_range": {
                    "start": validated_data["start_date"].isoformat(),
                    "end": validated_data["end_date"].isoformat(),
                },
                "count": expenses.count(),
                "expenses": serializer.data,
            }
        )
