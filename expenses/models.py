from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class User(models.Model):
    """
    User model for expense tracking.
    Simple user without authentication.
    """
    username = models.CharField(
        max_length=150,
        unique=True,
        db_index=True,
        verbose_name='Username',
        help_text='Unique username for the user'
    )
    email = models.EmailField(
        unique=True,
        db_index=True,
        verbose_name='Email Address',
        help_text='Unique email address for the user'
    )
    
    class Meta:
        ordering = ['username']
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        indexes = [
            models.Index(fields=['username'], name='user_username_idx'),
            models.Index(fields=['email'], name='user_email_idx'),
        ]
    
    def __str__(self):
        return self.username


class Expense(models.Model):
    """
    Expense model for tracking user expenses.
    """
    CATEGORY_CHOICES = [
        ('Food', 'Food'),
        ('Travel', 'Travel'),
        ('Utilities', 'Utilities'),
    ]
    
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='expenses',
        verbose_name='User',
        help_text='User who made this expense'
    )
    title = models.CharField(
        max_length=200,
        verbose_name='Title',
        help_text='Short description of the expense'
    )
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        verbose_name='Amount',
        help_text='Expense amount (must be positive)'
    )
    date = models.DateField(
        db_index=True,
        verbose_name='Date',
        help_text='Date of the expense'
    )
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        db_index=True,
        verbose_name='Category',
        help_text='Expense category'
    )
    
    class Meta:
        ordering = ['-date', '-id']
        verbose_name = 'Expense'
        verbose_name_plural = 'Expenses'
        indexes = [
            models.Index(fields=['-date', '-id'], name='expense_date_id_idx'),
            models.Index(fields=['user', 'date'], name='expense_user_date_idx'),
            models.Index(fields=['user', 'category'], name='expense_user_cat_idx'),
        ]
    
    def __str__(self):
        return f"{self.title} - ${self.amount} ({self.category})"
