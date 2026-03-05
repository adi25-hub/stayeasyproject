import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'stayease.settings')
django.setup()

from accounts.models import User
from hotels.models import Hotel

# Create owner user if not exists
owner, created = User.objects.get_or_create(
    username='hotelowner',
    defaults={
        'email': 'owner@stayease.com',
        'first_name': 'Hotel',
        'last_name': 'Owner',
        'role': 'owner',
        'is_staff': True,
    }
)
if created:
    owner.set_password('owner123')
    owner.save()
    print("Owner user created!")
else:
    print("Owner user already exists!")

# Hotel data with placeholder images from Unsplash
hotels_data = [
    {
        'name': 'Raja Ram Hotel',
        'city': 'Nanded',
        'address': 'Station Road, Nanded, Maharashtra',
        'description': 'A luxurious hotel in the heart of Nanded with modern amenities and excellent service.',
        'rating': 4.5,
        'price_per_night': 1500,
        'approved': True,
        'image': 'https://images.unsplash.com/photo-1566073771259-6a8506099945?w=800'
    },
    {
        'name': 'Grand Palace Hotel',
        'city': 'Mumbai',
        'address': 'Marine Drive, Mumbai, Maharashtra',
        'description': 'Experience luxury at its finest with stunning ocean views and world-class amenities.',
        'rating': 4.8,
        'price_per_night': 8500,
        'approved': True,
        'image': 'https://images.unsplash.com/photo-1582719508461-905c673771fd?w=800'
    },
    {
        'name': 'Sun Beach Resort',
        'city': 'Goa',
        'address': 'Baga Beach, Goa',
        'description': 'Beachfront resort with direct access to the famous Baga Beach.',
        'rating': 4.6,
        'price_per_night': 6500,
        'approved': True,
        'image': 'https://images.unsplash.com/photo-1520250497591-112f2f40a3f4?w=800'
    },
    {
        'name': 'Mountain View Inn',
        'city': 'Manali',
        'address': 'Mall Road, Manali, Himachal Pradesh',
        'description': 'Cozy hotel with breathtaking views of the Himalayas.',
        'rating': 4.3,
        'price_per_night': 3500,
        'approved': True,
        'image': 'https://images.unsplash.com/photo-1542314831-068cd1dbfeeb?w=800'
    },
    {
        'name': 'Heritage Hotel',
        'city': 'Jaipur',
        'address': 'MI Road, Jaipur, Rajasthan',
        'description': 'Traditional Rajasthani hospitality meets modern comfort.',
        'rating': 4.7,
        'price_per_night': 5500,
        'approved': True,
        'image': 'https://images.unsplash.com/photo-1564501049412-61c2a3083791?w=800'
    },
    {
        'name': 'Lake View Resort',
        'city': 'Udaipur',
        'address': 'Lake Pichola, Udaipur, Rajasthan',
        'description': 'Serene lakeside resort with beautiful views of Lake Pichola.',
        'rating': 4.4,
        'price_per_night': 4800,
        'approved': True,
        'image': 'https://images.unsplash.com/photo-1571896349842-33c89424de2d?w=800'
    },
    {
        'name': 'City Center Hotel',
        'city': 'Delhi',
        'address': 'Connaught Place, New Delhi',
        'description': 'Perfectly located in the heart of Delhi for business travelers.',
        'rating': 4.2,
        'price_per_night': 4200,
        'approved': True,
        'image': 'https://images.unsplash.com/photo-1551882547-ff40c63fe5fa?w=800'
    },
    {
        'name': 'Tech City Hotel',
        'city': 'Bangalore',
        'address': 'MG Road, Bangalore, Karnataka',
        'description': 'Modern hotel in the tech hub of India with all business facilities.',
        'rating': 4.5,
        'price_per_night': 5000,
        'approved': True,
        'image': 'https://images.unsplash.com/photo-1590490360182-c33d57733427?w=800'
    },
    {
        'name': 'Beach Paradise Resort',
        'city': 'Kerala',
        'address': 'Kovalam Beach, Trivandrum, Kerala',
        'description': 'Ayurvedic spa and beach resort in beautiful Kerala.',
        'rating': 4.6,
        'price_per_night': 5800,
        'approved': True,
        'image': 'https://images.unsplash.com/photo-1571003123894-1f0594d2b5d9?w=800'
    },
    {
        'name': 'Desert Night Camp',
        'city': 'Jaisalmer',
        'address': 'Sam Sand Dunes, Jaisalmer, Rajasthan',
        'description': 'Unique desert camping experience with cultural performances.',
        'rating': 4.3,
        'price_per_night': 2500,
        'approved': True,
        'image': 'https://images.unsplash.com/photo-1469854523086-cc02fe5d8800?w=800'
    },
    {
        'name': 'Garden View Hotel',
        'city': 'Hyderabad',
        'address': 'Banjara Hills, Hyderabad, Telangana',
        'description': 'Luxurious hotel with beautiful gardens and fine dining.',
        'rating': 4.4,
        'price_per_night': 4500,
        'approved': True,
        'image': 'https://images.unsplash.com/photo-1618773928121-c32242e63f39?w=800'
    },
    {
        'name': 'River Side Inn',
        'city': 'Rishikesh',
        'address': 'Ganga Bank, Rishikesh, Uttarakhand',
        'description': 'Spiritual retreat by the holy Ganges with yoga sessions.',
        'rating': 4.5,
        'price_per_night': 3200,
        'approved': True,
        'image': 'https://images.unsplash.com/photo-1544144433-d50aff500b91?w=800'
    },
    {
        'name': 'Silk Route Hotel',
        'city': 'Darjeeling',
        'address': 'Mall Road, Darjeeling, West Bengal',
        'description': 'Colonial charm with stunning views of Kanchenjunga.',
        'rating': 4.6,
        'price_per_night': 3800,
        'approved': True,
        'image': 'https://images.unsplash.com/photo-1568084680786-a84f91d1153c?w=800'
    },
    {
        'name': 'Backwater Resort',
        'city': 'Alleppey',
        'address': 'Punnamada Lake, Alleppey, Kerala',
        'description': 'Houseboat experience in the beautiful Kerala backwaters.',
        'rating': 4.7,
        'price_per_night': 7500,
        'approved': True,
        'image': 'https://images.unsplash.com/photo-1596394516093-501ba68a0ba6?w=800'
    },
    {
        'name': 'Hill Station Hotel',
        'city': 'Ooty',
        'address': 'Lake Road, Ooty, Tamil Nadu',
        'description': 'Queen of hill stations with pleasant weather year-round.',
        'rating': 4.3,
        'price_per_night': 2800,
        'approved': True,
        'image': 'https://images.unsplash.com/photo-1587181951163-7a07316536d4?w=800'
    },
    {
        'name': 'Taj View Hotel',
        'city': 'Agra',
        'address': 'Taj East Gate Road, Agra, Uttar Pradesh',
        'description': 'Walking distance from the Taj Mahal with luxurious rooms.',
        'rating': 4.8,
        'price_per_night': 6500,
        'approved': True,
        'image': 'https://images.unsplash.com/photo-1590490360182-c33d57733427?w=800'
    },
    {
        'name': 'Valley Flower Hotel',
        'city': 'Shimla',
        'address': 'The Mall, Shimla, Himachal Pradesh',
        'description': 'Classic hill station hotel with colonial architecture.',
        'rating': 4.4,
        'price_per_night': 3600,
        'approved': True,
        'image': 'https://images.unsplash.com/photo-1566665797739-1674de7a421a?w=800'
    },
    {
        'name': 'Metro Business Hotel',
        'city': 'Pune',
        'address': 'FC Road, Pune, Maharashtra',
        'description': 'Perfect for business travelers with conference facilities.',
        'rating': 4.2,
        'price_per_night': 4000,
        'approved': True,
        'image': 'https://images.unsplash.com/photo-1590490359683-658d3d23f972?w=800'
    },
    {
        'name': 'Airport Link Hotel',
        'city': 'Chennai',
        'address': 'Airport Road, Chennai, Tamil Nadu',
        'description': 'Convenient stay with easy airport access.',
        'rating': 4.1,
        'price_per_night': 3500,
        'approved': True,
        'image': 'https://images.unsplash.com/photo-1578683010236-d716f9a3f461?w=800'
    },
    {
        'name': 'Buddha Resort',
        'city': 'Bodh Gaya',
        'address': 'Near Mahabodhi Temple, Bihar',
        'description': 'Peaceful retreat near the sacred Buddhist pilgrimage site.',
        'rating': 4.5,
        'price_per_night': 2200,
        'approved': True,
        'image': 'https://images.unsplash.com/photo-1590490359683-658d3d23f972?w=800'
    },
]

# Add hotels
for hotel_data in hotels_data:
    image_url = hotel_data.pop('image')
    hotel, created = Hotel.objects.get_or_create(
        name=hotel_data['name'],
        city=hotel_data['city'],
        defaults={
            'owner': owner,
            **hotel_data
        }
    )
    if created:
        # For demo, we'll just store the URL in the image field
        # In production, you would download and save the actual image
        hotel.image = image_url
        hotel.save()
        print(f"Created: {hotel.name}")
    else:
        # Update existing hotel with new data (especially price_per_night)
        for key, value in hotel_data.items():
            setattr(hotel, key, value)
        hotel.save()
        print(f"Updated: {hotel.name}")

print(f"\nTotal hotels in database: {Hotel.objects.count()}")
