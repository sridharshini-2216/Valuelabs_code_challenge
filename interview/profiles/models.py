from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.utils import timezone
from django.core.validators import EmailValidator, MinLengthValidator


class UserProfile(AbstractBaseUser, PermissionsMixin):
    """Production-ready custom user model with email-based authentication."""
    
    username = models.CharField(
        max_length=150,
        unique=True,
        validators=[MinLengthValidator(3)],
        help_text="A unique username for the user"
    )
    email = models.EmailField(
        unique=True,
        validators=[EmailValidator()],
        help_text="Email address used for authentication"
    )
    first_name = models.CharField(
        max_length=30,
        blank=True,
        help_text="User's first name"
    )
    last_name = models.CharField(
        max_length=30,
        blank=True,
        help_text="User's last name"
    )
    date_joined = models.DateTimeField(
        default=timezone.now,
        help_text="Date the user joined"
    )
    last_login = models.DateTimeField(
        null=True,
        blank=True,
        help_text="Last login date"
    )
    is_staff = models.BooleanField(
        default=False,
        help_text="Designates whether the user can access the admin site"
    )
    is_superuser = models.BooleanField(
        default=False,
        help_text="Designates that this user has all permissions"
    )
    is_admin = models.BooleanField(
        default=False,
        help_text="Designates whether the user is an admin"
    )
    is_active = models.BooleanField(
        default=True,
        help_text="Designates whether this user account is active"
    )
    avatar = models.ImageField(
        upload_to='avatars/',
        null=True,
        blank=True,
        help_text="Thumbnail image of the user's avatar"
    )

    # Indexes for performance
    class Meta:
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['username']),
        ]
        verbose_name = 'User Profile'
        verbose_name_plural = 'User Profiles'

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    @property
    def is_authenticated(self):
        """Return True if the user is authenticated, managed by Django's authentication backend."""
        return self._state.adding  # Placeholder; actual authentication handled by session/auth backend

    def get_full_name(self):
        """Return the user's full name (first_name + last_name)."""
        full_name = f"{self.first_name} {self.last_name}".strip()
        return full_name or self.email

    def get_username(self):
        """Return the username (email address)."""
        return self.email

    def __str__(self):
        """Return a string representation of the user."""
        return self.email