from django.contrib.auth.models import User
from register.models import StaffPresence, Card
from django.db import IntegrityError
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Create a test user
try:
    test_user = User.objects.create_user(
        username=os.getenv('TEST_USER_USERNAME'),
        email=os.getenv('TEST_USER_EMAIL'),
        password=os.getenv('TEST_USER_PASSWORD'),
        first_name='Test',
        last_name='User'
    )
    print(f"Test user '{test_user.username}' created successfully!")
except IntegrityError:
    test_user = User.objects.get(username=os.getenv('TEST_USER_USERNAME'))
    print(f"Using existing test user '{test_user.username}'")

# Create or get a Card for the test user (admin card)
try:
    card, created = Card.objects.get_or_create(
        card_number='TEST123456',
        defaults={'name': 'Test User', 'user': test_user, 'is_admin': True}
    )
    if created:
        print(f"Card '{card.card_number}' created for user '{test_user.username}'")
    else:
        print(f"Using existing card '{card.card_number}' for user '{test_user.username}'")
except IntegrityError:
    card = Card.objects.get(card_number='TEST123456')
    print(f"Using existing card '{card.card_number}' for user '{test_user.username}'")

# Create a staff presence record for the test user
try:
    presence, created = StaffPresence.objects.get_or_create(user=test_user)
    if created:
        print(f"Staff presence record created for user '{test_user.username}'")
    else:
        print(f"Using existing staff presence record for user '{test_user.username}'")
except Exception as e:
    print(f"Error creating staff presence record: {e}")

print("\nTest data created successfully!")
print(f"You can now use the RFID tag ID '{rfid_tag.tag_id}' for testing the API.")
