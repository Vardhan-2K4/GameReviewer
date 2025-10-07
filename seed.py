import random
from faker import Faker
from app import app, db, User, Review, bcrypt

fake = Faker()

games_data = [
    ("The Witcher 3: Wild Hunt", "https://image.api.playstation.com/vulcan/ap/rnd/202211/2219/cM353r41aUFmS125i35oJ19w.png"),
    ("Red Dead Redemption 2", "https://image.api.playstation.com/vulcan/ap/rnd/202107/3100/uc3Nn447x85iP5deC4s1aL1f.png"),
    ("The Legend of Zelda: Breath of the Wild", "https://assets.nintendo.com/image/upload/c_fill,w_1200/q_auto:best/f_auto/dpr_2.0/ncom/software/switch/70010000000025/7137262b5a64d921e193653f8aa0b722925abc5680380ca0e18a5cfd91697f28"),
    ("Elden Ring", "https://image.api.playstation.com/vulcan/ap/rnd/202110/2000/aGhopp3MHpYyKresrQ1pjdgG.png"),
    ("God of War Ragnarök", "https://image.api.playstation.com/vulcan/ap/rnd/202207/1117/a139b96506a48b3fce2213759c991448b1c4b75a40ffb087.png"),
    ("Baldur's Gate 3", "https://image.api.playstation.com/vulcan/ap/rnd/202306/0119/62d6693a0d1f473859d040a43053229b354bd71441b8f654.png"),
    ("Cyberpunk 2077", "https://image.api.playstation.com/vulcan/ap/rnd/202211/0711/kh4MUIu42d22R66oBeyN2crE.png"),
    ("Hades", "https://image.api.playstation.com/vulcan/img/rnd/202106/1018/cMv5V3s0EAb2L1a5F1m193v8.png"),
    ("Stardew Valley", "https://image.api.playstation.com/vulcan/img/rnd/202010/2617/p9sH6nF44p28Q1Sg58o92Sbf.png"),
    ("Hollow Knight", "https://image.api.playstation.com/vulcan/ap/rnd/202011/2023/zQWf4gV9s2O2udfGvO2XruVO.png")
]

with app.app_context():
    print("Deleting existing data...")
    db.session.query(Review).delete()
    db.session.query(User).delete()
    db.session.commit()

    print("Creating dummy users...")
    users = []
    for i in range(10):
        username = fake.user_name()
        email = fake.email()
        password = bcrypt.generate_password_hash('password123').decode('utf-8')
        user = User(username=username, email=email, password=password)
        users.append(user)
        db.session.add(user)
    db.session.commit()
    print(f"{len(users)} users created.")

    print("Creating dummy reviews...")
    reviews_to_create = []
    for _ in range(50):
        game_title, image_url = random.choice(games_data)
        author = random.choice(users)
        review = Review(
            game_title=game_title,
            image_url=image_url,
            rating=random.randint(4, 10),
            content=fake.paragraph(nb_sentences=5),
            author=author
        )
        reviews_to_create.append(review)
    db.session.add_all(reviews_to_create)
    db.session.commit()
    print(f"{len(reviews_to_create)} reviews created.")

print("Database has been populated!")