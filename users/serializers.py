from rest_framework import serializers
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

from .models import User, UserProfile


class UserSerializer(serializers.ModelSerializer):
    """Serializer for User model."""

    class Meta:
        model = User
        fields = ('id', 'email', 'first_name', 'last_name', 'username', 'is_active')
        read_only_fields = ('id',)


class UserProfileSerializer(serializers.ModelSerializer):
    """Serializer for UserProfile model."""

    user = UserSerializer(read_only=True)

    class Meta:
        model = UserProfile
        fields = (
            'uuid',
            'user',
            'display_name',
            'bio',
            'avatar',
            'cover_image',
            'website',
            'location',
            'profession',
            'twitter_url',
            'linkedin_url',
            'github_url',
            'instagram_url',
            'facebook_url',
            'is_active',
            'created_at',
            'updated_at',
        )
        read_only_fields = (
            'uuid',
            'user',
            'created_at',
            'updated_at',
        )


class RegistrationSerializer(serializers.ModelSerializer):
    """Serializer for user registration."""

    password = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'},
        min_length=8,
    )
    password2 = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'},
        label='Confirm password',
    )
    first_name = serializers.CharField(required=False, allow_blank=True)
    last_name = serializers.CharField(required=False, allow_blank=True)

    class Meta:
        model = User
        fields = (
            'email',
            'first_name',
            'last_name',
            'password',
            'password2',
        )
        extra_kwargs = {
            'password': {'write_only': True},
        }

    def validate(self, data):
        """Validate password match."""
        if data['password'] != data['password2']:
            raise serializers.ValidationError(
                {'password': "Passwords don't match."}
            )
        return data

    def validate_email(self, value):
        """Validate email uniqueness."""
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                'A user with this email already exists.'
            )
        return value

    def create(self, validated_data):
        """Create user with password."""
        validated_data.pop('password2')
        password = validated_data.pop('password')
        user = User.objects.create_user(**validated_data, password=password)
        return user


class LoginSerializer(serializers.Serializer):
    """Serializer for user login."""

    email = serializers.EmailField()
    password = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'},
    )

    def validate(self, data):
        """Validate user credentials."""
        email = data.get('email')
        password = data.get('password')

        if not email or not password:
            raise serializers.ValidationError(
                'Email and password are required.'
            )

        user = authenticate(username=email, password=password)
        if not user:
            raise serializers.ValidationError(
                'Invalid email or password.'
            )

        data['user'] = user
        return data


class TokenSerializer(serializers.Serializer):
    """Serializer for returning JWT tokens."""

    access = serializers.CharField()
    refresh = serializers.CharField()
    user = UserSerializer(read_only=True)


class ChangePasswordSerializer(serializers.Serializer):
    """Serializer for changing password."""

    old_password = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'},
    )
    new_password = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'},
        min_length=8,
    )
    new_password2 = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'},
    )

    def validate(self, data):
        """Validate passwords match."""
        if data['new_password'] != data['new_password2']:
            raise serializers.ValidationError(
                {'new_password': "New passwords don't match."}
            )
        return data
