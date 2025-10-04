from rest_framework import serializers
from .models import User, Expense
from decimal import Decimal


class UserSerializer(serializers.ModelSerializer):
    """
    Serializer for User model.
    """
    class Meta:
        model = User
        fields = ['id', 'username', 'email']
        read_only_fields = ['id']
        extra_kwargs = {
            'username': {
                'help_text': 'Unique username for the user',
                'error_messages': {
                    'unique': 'A user with this username already exists.',
                    'required': 'Username is required.',
                    'blank': 'Username cannot be blank.'
                }
            },
            'email': {
                'help_text': 'Unique email address',
                'error_messages': {
                    'unique': 'A user with this email already exists.',
                    'required': 'Email is required.',
                    'invalid': 'Enter a valid email address.'
                }
            }
        }


class ExpenseSerializer(serializers.ModelSerializer):
    """
    Serializer for Expense model with custom validation.
    Includes nested user details for read operations.
    """
    user_details = UserSerializer(source='user', read_only=True)
    
    class Meta:
        model = Expense
        fields = ['id', 'user', 'user_details', 'title', 'amount', 'date', 'category']
        read_only_fields = ['id']
        extra_kwargs = {
            'title': {
                'help_text': 'Short description of the expense',
                'error_messages': {
                    'required': 'Title is required.',
                    'blank': 'Title cannot be blank.'
                }
            },
            'amount': {
                'help_text': 'Expense amount (must be positive)',
                'error_messages': {
                    'required': 'Amount is required.',
                    'invalid': 'Enter a valid number.',
                    'max_digits': 'Ensure that there are no more than 10 digits in total.',
                    'max_decimal_places': 'Ensure that there are no more than 2 decimal places.'
                }
            },
            'date': {
                'help_text': 'Date of the expense (YYYY-MM-DD)',
                'error_messages': {
                    'required': 'Date is required.',
                    'invalid': 'Enter a valid date in YYYY-MM-DD format.'
                }
            },
            'category': {
                'help_text': 'Expense category (Food, Travel, or Utilities)',
                'error_messages': {
                    'required': 'Category is required.',
                    'invalid_choice': 'Category must be one of: Food, Travel, Utilities.'
                }
            },
            'user': {
                'help_text': 'User ID who made this expense',
                'error_messages': {
                    'required': 'User is required.',
                    'does_not_exist': 'User with id {pk_value} does not exist.'
                }
            }
        }
    
    def validate_amount(self, value):
        """
        Validate that amount is positive.
        Note: MinValueValidator in model also validates, but this provides better error message.
        """
        if value <= 0:
            raise serializers.ValidationError("Amount must be positive (greater than 0).")
        return value


class DateRangeInputSerializer(serializers.Serializer):
    """
    Input serializer for date range filtering.
    Validates query parameters for by-date-range endpoint.
    """
    user_id = serializers.IntegerField(
        required=True,
        min_value=1,
        help_text='User ID',
        error_messages={
            'required': 'user_id parameter is required',
            'invalid': 'user_id must be a valid integer',
            'min_value': 'user_id must be at least 1'
        }
    )
    start_date = serializers.DateField(
        required=True,
        input_formats=['%Y-%m-%d'],
        help_text='Start date in YYYY-MM-DD format',
        error_messages={
            'required': 'start_date parameter is required',
            'invalid': 'Invalid date format. Use YYYY-MM-DD'
        }
    )
    end_date = serializers.DateField(
        required=True,
        input_formats=['%Y-%m-%d'],
        help_text='End date in YYYY-MM-DD format',
        error_messages={
            'required': 'end_date parameter is required',
            'invalid': 'Invalid date format. Use YYYY-MM-DD'
        }
    )
    
    def validate(self, data):
        """
        Check that start_date is before or equal to end_date.
        """
        if data['start_date'] > data['end_date']:
            raise serializers.ValidationError(
                "start_date must be before or equal to end_date"
            )
        return data


class CategorySummaryInputSerializer(serializers.Serializer):
    """
    Input serializer for category summary.
    Validates query parameters for category-summary endpoint.
    """
    user_id = serializers.IntegerField(
        required=True,
        min_value=1,
        help_text='User ID',
        error_messages={
            'required': 'user_id parameter is required',
            'invalid': 'user_id must be a valid integer',
            'min_value': 'user_id must be at least 1'
        }
    )
    year = serializers.IntegerField(
        required=True,
        min_value=2000,
        max_value=2100,
        help_text='Year (e.g., 2024)',
        error_messages={
            'required': 'year parameter is required',
            'invalid': 'year must be a valid integer',
            'min_value': 'year must be at least 2000',
            'max_value': 'year must be at most 2100'
        }
    )
    month = serializers.IntegerField(
        required=True,
        min_value=1,
        max_value=12,
        help_text='Month (1-12)',
        error_messages={
            'required': 'month parameter is required',
            'invalid': 'month must be a valid integer',
            'min_value': 'month must be between 1 and 12',
            'max_value': 'month must be between 1 and 12'
        }
    )

