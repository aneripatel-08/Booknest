from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from books.models import Category, Book
import random

User = get_user_model()

class Command(BaseCommand):
    help = 'Seeds database with 10 categories and 100 books (10 books per category) with Indian Rupee prices and realistic details.'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.WARNING("Starting BookNest Seeding process..."))

        # 1. Create Admin User
        admin_user, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@booknest.in',
                'first_name': 'BookNest',
                'last_name': 'Admin',
                'is_staff': True,
                'is_superuser': True,
            }
        )
        if created:
            admin_user.set_password('admin123')
            admin_user.save()
            self.stdout.write(self.style.SUCCESS("Created Superuser: admin / admin123"))

        # 2. Create Regular Demo Users
        user1, _ = User.objects.get_or_create(
            username='rahul_reads',
            defaults={'email': 'rahul@gmail.com', 'first_name': 'Rahul', 'last_name': 'Sharma', 'address': 'MG Road, Indiranagar, Bangalore - 560038', 'phone_number': '+91 9876543210'}
        )
        user1.set_password('user123')
        user1.save()

        user2, _ = User.objects.get_or_create(
            username='priya_books',
            defaults={'email': 'priya@gmail.com', 'first_name': 'Priya', 'last_name': 'Verma', 'address': 'Connaught Place, New Delhi - 110001', 'phone_number': '+91 9876543211'}
        )
        user2.set_password('user123')
        user2.save()

        # 3. Categories Data
        categories_data = [
            {
                "name": "Fiction",
                "description": "Engaging novels, classics, contemporary storytelling, and imaginative narratives.",
                "image": "https://images.unsplash.com/photo-1512820790803-83ca734da794?auto=format&fit=crop&w=600&q=80",
                "books": [
                    ("The Silent Patient", "Alex Michaelides", "9781250301697", 399, 120, 8, False, "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?auto=format&fit=crop&w=600&q=80"),
                    ("The Alchemist", "Paulo Coelho", "9780062315007", 299, 90, 12, False, "https://images.unsplash.com/photo-1544947950-fa07a98d237f?auto=format&fit=crop&w=600&q=80"),
                    ("To Kill a Mockingbird", "Harper Lee", "9780061120084", 450, 140, 5, False, "https://images.unsplash.com/photo-1543002588-bfa74002ed7e?auto=format&fit=crop&w=600&q=80"),
                    ("1984", "George Orwell", "9780451524935", 350, 110, 10, False, "https://images.unsplash.com/photo-1516979187457-637abb4f9353?auto=format&fit=crop&w=600&q=80"),
                    ("Pride and Prejudice", "Jane Austen", "9780141439518", 280, 80, 7, False, "https://images.unsplash.com/photo-1512820790803-83ca734da794?auto=format&fit=crop&w=600&q=80"),
                    ("The Great Gatsby", "F. Scott Fitzgerald", "9780743273565", 320, 100, 4, False, "https://images.unsplash.com/photo-1495640388908-05fa85288e61?auto=format&fit=crop&w=600&q=80"),
                    ("Midnight's Children", "Salman Rushdie", "9780812976533", 499, 150, 6, False, "https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?auto=format&fit=crop&w=600&q=80"),
                    ("The God of Small Things", "Arundhati Roy", "9780812979657", 420, 130, 9, False, "https://images.unsplash.com/photo-1476275466078-4007374efbbe?auto=format&fit=crop&w=600&q=80"),
                    ("Life of Pi", "Yann Martel", "9780156027328", 380, 115, 0, False, "https://images.unsplash.com/photo-1510172951991-856a654063f9?auto=format&fit=crop&w=600&q=80"),
                    ("A Thousand Splendid Suns", "Khaled Hosseini", "9781594489501", 450, 140, 15, False, "https://images.unsplash.com/photo-1497633762265-9d179a990aa6?auto=format&fit=crop&w=600&q=80"),
                ]
            },
            {
                "name": "Academic & Textbooks",
                "description": "Curriculum books, Engineering, Medical, Commerce, and Higher Education textbooks.",
                "image": "https://images.unsplash.com/photo-1497633762265-9d179a990aa6?auto=format&fit=crop&w=600&q=80",
                "books": [
                    ("Concepts of Physics Vol 1", "H.C. Verma", "9788177091878", 550, 180, 15, True, "https://images.unsplash.com/photo-1532012197267-da84d127e765?auto=format&fit=crop&w=600&q=80"),
                    ("Higher Engineering Mathematics", "B.S. Grewal", "9788174091955", 799, 250, 20, True, "https://images.unsplash.com/photo-1509228468518-180dd4864904?auto=format&fit=crop&w=600&q=80"),
                    ("Organic Chemistry", "Morrison & Boyd", "9788131704899", 899, 290, 10, True, "https://images.unsplash.com/photo-1532094349884-543bc11b234d?auto=format&fit=crop&w=600&q=80"),
                    ("Fundamentals of Physics", "Halliday & Resnick", "9788126514427", 950, 310, 8, True, "https://images.unsplash.com/photo-1456513080510-7bf3a84b82f8?auto=format&fit=crop&w=600&q=80"),
                    ("Introduction to Algorithms", "Cormen, Leiserson, Rivest", "9780262033848", 1200, 390, 6, True, "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?auto=format&fit=crop&w=600&q=80"),
                    ("Principles of Microeconomics", "N. Gregory Mankiw", "9788131505779", 680, 220, 14, True, "https://images.unsplash.com/photo-1460925895917-afdab827c52f?auto=format&fit=crop&w=600&q=80"),
                    ("Indian Economy", "Ramesh Singh", "9789353162788", 650, 200, 18, True, "https://images.unsplash.com/photo-1526304640581-d334cdbbf45e?auto=format&fit=crop&w=600&q=80"),
                    ("Gray's Anatomy for Students", "Richard Drake", "9780702051319", 1850, 550, 4, True, "https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?auto=format&fit=crop&w=600&q=80"),
                    ("Data Structures & Algorithms in Python", "Michael T. Goodrich", "9781118290279", 720, 240, 11, True, "https://images.unsplash.com/photo-1555066931-4365d14bab8c?auto=format&fit=crop&w=600&q=80"),
                    ("Modern Operating Systems", "Andrew S. Tanenbaum", "9789332575776", 840, 270, 7, True, "https://images.unsplash.com/photo-1517694712202-14dd9538aa97?auto=format&fit=crop&w=600&q=80"),
                ]
            },
            {
                "name": "Competitive Exams",
                "description": "UPSC, JEE, NEET, SSC, Banking, GATE, and CAT preparation guides.",
                "image": "https://images.unsplash.com/photo-1434030216411-0b793f4b4173?auto=format&fit=crop&w=600&q=80",
                "books": [
                    ("Indian Polity for Civil Services", "M. Laxmikanth", "9789352604883", 750, 240, 25, True, "https://images.unsplash.com/photo-1453728013993-6d66e9c9123a?auto=format&fit=crop&w=600&q=80"),
                    ("Quantitative Aptitude for Competitive Examinations", "R.S. Aggarwal", "9789352530168", 699, 220, 30, True, "https://images.unsplash.com/photo-1509228468518-180dd4864904?auto=format&fit=crop&w=600&q=80"),
                    ("Certificate Physical and Human Geography", "G.C. Leong", "9780195628166", 380, 120, 18, True, "https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?auto=format&fit=crop&w=600&q=80"),
                    ("A Modern Approach to Verbal Reasoning", "R.S. Aggarwal", "9789352530977", 580, 190, 16, True, "https://images.unsplash.com/photo-1456513080510-7bf3a84b82f8?auto=format&fit=crop&w=600&q=80"),
                    ("Word Power Made Easy", "Norman Lewis", "9788183071000", 199, 60, 40, False, "https://images.unsplash.com/photo-1457369804613-52c61a468e7d?auto=format&fit=crop&w=600&q=80"),
                    ("Objective General English", "S.P. Bakshi", "9789312149454", 399, 130, 22, True, "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?auto=format&fit=crop&w=600&q=80"),
                    ("NCERT History Class 6-12 Set", "NCERT Experts", "9788174500001", 999, 320, 12, True, "https://images.unsplash.com/photo-1497633762265-9d179a990aa6?auto=format&fit=crop&w=600&q=80"),
                    ("Fast Track Objective Arithmetic", "Rajesh Verma", "9789313196488", 450, 140, 19, True, "https://images.unsplash.com/photo-1509228468518-180dd4864904?auto=format&fit=crop&w=600&q=80"),
                    ("General Knowledge 2026", "Manohar Pandey", "9789325298101", 299, 90, 35, False, "https://images.unsplash.com/photo-1456513080510-7bf3a84b82f8?auto=format&fit=crop&w=600&q=80"),
                    ("GATE Computer Science & IT", "Made Easy Editorial", "9789388137001", 890, 280, 8, True, "https://images.unsplash.com/photo-1517694712202-14dd9538aa97?auto=format&fit=crop&w=600&q=80"),
                ]
            },
            {
                "name": "Comics & Graphic Novels",
                "description": "Marvel, DC, Manga, Chacha Chaudhary, Tintin, and Illustrated masterworks.",
                "image": "https://images.unsplash.com/photo-1534447677768-be436bb09401?auto=format&fit=crop&w=600&q=80",
                "books": [
                    ("Batman: The Killing Joke", "Alan Moore", "9781401216672", 599, 180, 7, False, "https://images.unsplash.com/photo-1607604276583-eef5d076aa5f?auto=format&fit=crop&w=600&q=80"),
                    ("Watchmen", "Alan Moore & Dave Gibbons", "9781401238964", 999, 310, 5, False, "https://images.unsplash.com/photo-1612036782180-6f0b6cd846fe?auto=format&fit=crop&w=600&q=80"),
                    ("Tintin in Tibet", "Hergé", "9780316358392", 399, 120, 10, False, "https://images.unsplash.com/photo-1589829085413-56de8ae18c73?auto=format&fit=crop&w=600&q=80"),
                    ("Chacha Chaudhary Special Collection", "Pran Kumar Sharma", "9788174800012", 299, 90, 15, False, "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?auto=format&fit=crop&w=600&q=80"),
                    ("Asterix the Gaul", "René Goscinny", "9780751508123", 450, 140, 8, False, "https://images.unsplash.com/photo-1534447677768-be436bb09401?auto=format&fit=crop&w=600&q=80"),
                    ("Attack on Titan Vol 1", "Hajime Isayama", "9781612620244", 699, 210, 12, False, "https://images.unsplash.com/photo-1578632767115-351597cf2477?auto=format&fit=crop&w=600&q=80"),
                    ("Naruto Vol 1: Uzumaki Naruto", "Masashi Kishimoto", "9781569319001", 650, 200, 14, False, "https://images.unsplash.com/photo-1578632767115-351597cf2477?auto=format&fit=crop&w=600&q=80"),
                    ("Maus: A Survivor's Tale", "Art Spiegelman", "9780679748403", 750, 240, 6, False, "https://images.unsplash.com/photo-1544947950-fa07a98d237f?auto=format&fit=crop&w=600&q=80"),
                    ("Spider-Man: Into the Spider-Verse", "Phil Lord", "9781789090628", 850, 260, 9, False, "https://images.unsplash.com/photo-1607604276583-eef5d076aa5f?auto=format&fit=crop&w=600&q=80"),
                    ("Akira Vol 1", "Katsuhiro Otomo", "9781935429029", 1100, 350, 4, False, "https://images.unsplash.com/photo-1612036782180-6f0b6cd846fe?auto=format&fit=crop&w=600&q=80"),
                ]
            },
            {
                "name": "Non-Fiction & History",
                "description": "True stories, philosophy, historical accounts, business, and economics.",
                "image": "https://images.unsplash.com/photo-1461360370896-922624d12aa1?auto=format&fit=crop&w=600&q=80",
                "books": [
                    ("Sapiens: A Brief History of Humankind", "Yuval Noah Harari", "9780062316097", 499, 150, 20, False, "https://images.unsplash.com/photo-1461360370896-922624d12aa1?auto=format&fit=crop&w=600&q=80"),
                    ("Homo Deus: A Brief History of Tomorrow", "Yuval Noah Harari", "9780062464316", 550, 170, 15, False, "https://images.unsplash.com/photo-1507842217343-583bb7270b66?auto=format&fit=crop&w=600&q=80"),
                    ("India After Gandhi", "Ramachandra Guha", "9780143119425", 699, 220, 10, True, "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?auto=format&fit=crop&w=600&q=80"),
                    ("Thinking, Fast and Slow", "Daniel Kahneman", "9780374533557", 499, 160, 11, False, "https://images.unsplash.com/photo-1544947950-fa07a98d237f?auto=format&fit=crop&w=600&q=80"),
                    ("Guns, Germs, and Steel", "Jared Diamond", "9780393317558", 580, 180, 8, False, "https://images.unsplash.com/photo-1495640388908-05fa85288e61?auto=format&fit=crop&w=600&q=80"),
                    ("The Anarchy: The Relentless Rise of the East India Company", "William Dalrymple", "9781635573954", 650, 200, 9, False, "https://images.unsplash.com/photo-1461360370896-922624d12aa1?auto=format&fit=crop&w=600&q=80"),
                    ("Freakonomics", "Steven D. Levitt", "9780060731335", 399, 120, 14, False, "https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?auto=format&fit=crop&w=600&q=80"),
                    ("Shoe Dog: A Memoir by the Creator of Nike", "Phil Knight", "9781501135927", 499, 150, 12, False, "https://images.unsplash.com/photo-1510172951991-856a654063f9?auto=format&fit=crop&w=600&q=80"),
                    ("The Psychology of Money", "Morgan Housel", "9789390166268", 350, 110, 25, False, "https://images.unsplash.com/photo-1554224155-8d04cb21cd6c?auto=format&fit=crop&w=600&q=80"),
                    ("Rich Dad Poor Dad", "Robert T. Kiyosaki", "9781612680194", 399, 120, 30, False, "https://images.unsplash.com/photo-1554224155-8d04cb21cd6c?auto=format&fit=crop&w=600&q=80"),
                ]
            },
            {
                "name": "Sci-Fi & Fantasy",
                "description": "Epic world-building, space exploration, dystopian futures, and magic realms.",
                "image": "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?auto=format&fit=crop&w=600&q=80",
                "books": [
                    ("Dune", "Frank Herbert", "9780441172719", 499, 150, 12, False, "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?auto=format&fit=crop&w=600&q=80"),
                    ("Harry Potter and the Philosopher's Stone", "J.K. Rowling", "9780747532743", 450, 140, 18, False, "https://images.unsplash.com/photo-1532012197267-da84d127e765?auto=format&fit=crop&w=600&q=80"),
                    ("The Lord of the Rings: The Fellowship of the Ring", "J.R.R. Tolkien", "9780261102354", 599, 180, 10, False, "https://images.unsplash.com/photo-1516979187457-637abb4f9353?auto=format&fit=crop&w=600&q=80"),
                    ("Project Hail Mary", "Andy Weir", "9780593135204", 550, 170, 8, False, "https://images.unsplash.com/photo-1451187580459-43490279c0fa?auto=format&fit=crop&w=600&q=80"),
                    ("The Martian", "Andy Weir", "9780553418026", 399, 120, 15, False, "https://images.unsplash.com/photo-1451187580459-43490279c0fa?auto=format&fit=crop&w=600&q=80"),
                    ("Neuromancer", "William Gibson", "9780441569564", 420, 130, 6, False, "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?auto=format&fit=crop&w=600&q=80"),
                    ("Foundation", "Isaac Asimov", "9780553293357", 380, 110, 9, False, "https://images.unsplash.com/photo-1507842217343-583bb7270b66?auto=format&fit=crop&w=600&q=80"),
                    ("Fahrenheit 451", "Ray Bradbury", "9781451673319", 350, 110, 11, False, "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?auto=format&fit=crop&w=600&q=80"),
                    ("The Three-Body Problem", "Cixin Liu", "9780765377067", 499, 150, 7, False, "https://images.unsplash.com/photo-1451187580459-43490279c0fa?auto=format&fit=crop&w=600&q=80"),
                    ("A Game of Thrones", "George R.R. Martin", "9780553573404", 650, 200, 14, False, "https://images.unsplash.com/photo-1516979187457-637abb4f9353?auto=format&fit=crop&w=600&q=80"),
                ]
            },
            {
                "name": "Biography & Memoir",
                "description": "Inspiring life journeys of leaders, visionaries, scientists, and artists.",
                "image": "https://images.unsplash.com/photo-1544717305-2782549b5136?auto=format&fit=crop&w=600&q=80",
                "books": [
                    ("Wings of Fire: An Autobiography", "A.P.J. Abdul Kalam", "9788173711466", 299, 90, 20, False, "https://images.unsplash.com/photo-1544717305-2782549b5136?auto=format&fit=crop&w=600&q=80"),
                    ("Steve Jobs", "Walter Isaacson", "9781451648539", 699, 220, 8, False, "https://images.unsplash.com/photo-1507842217343-583bb7270b66?auto=format&fit=crop&w=600&q=80"),
                    ("Becoming", "Michelle Obama", "9781524763138", 599, 190, 10, False, "https://images.unsplash.com/photo-1544947950-fa07a98d237f?auto=format&fit=crop&w=600&q=80"),
                    ("The Story of My Experiments with Truth", "Mahatma Gandhi", "9788172290085", 250, 80, 25, False, "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?auto=format&fit=crop&w=600&q=80"),
                    ("Long Walk to Freedom", "Nelson Mandela", "9780316548182", 499, 160, 9, False, "https://images.unsplash.com/photo-1495640388908-05fa85288e61?auto=format&fit=crop&w=600&q=80"),
                    ("Elon Musk", "Walter Isaacson", "9781982181284", 799, 260, 12, False, "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?auto=format&fit=crop&w=600&q=80"),
                    ("Playing It My Way", "Sachin Tendulkar", "9789351770299", 499, 150, 15, False, "https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?auto=format&fit=crop&w=600&q=80"),
                    ("Unbreakable", "Mary Kom", "9789351160090", 299, 90, 11, False, "https://images.unsplash.com/photo-1510172951991-856a654063f9?auto=format&fit=crop&w=600&q=80"),
                    ("An Ordinary Life: A Memoir", "Nawazuddin Siddiqui", "9780670089451", 399, 120, 6, False, "https://images.unsplash.com/photo-1544717305-2782549b5136?auto=format&fit=crop&w=600&q=80"),
                    ("Open: An Autobiography", "Andre Agassi", "9780307388407", 450, 140, 7, False, "https://images.unsplash.com/photo-1497633762265-9d179a990aa6?auto=format&fit=crop&w=600&q=80"),
                ]
            },
            {
                "name": "Self-Help & Growth",
                "description": "Personal development, productivity, mindset, habits, and mental wellness.",
                "image": "https://images.unsplash.com/photo-1506126613408-eca07ce68773?auto=format&fit=crop&w=600&q=80",
                "books": [
                    ("Atomic Habits", "James Clear", "9780735211292", 499, 150, 30, False, "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?auto=format&fit=crop&w=600&q=80"),
                    ("Ikigai: The Japanese Secret to a Long and Happy Life", "Héctor García", "9781786330895", 399, 120, 25, False, "https://images.unsplash.com/photo-1506126613408-eca07ce68773?auto=format&fit=crop&w=600&q=80"),
                    ("The Subtle Art of Not Giving a F*ck", "Mark Manson", "9780062457714", 450, 140, 22, False, "https://images.unsplash.com/photo-1544947950-fa07a98d237f?auto=format&fit=crop&w=600&q=80"),
                    ("Think and Grow Rich", "Napoleon Hill", "9781585424337", 250, 80, 35, False, "https://images.unsplash.com/photo-1554224155-8d04cb21cd6c?auto=format&fit=crop&w=600&q=80"),
                    ("How to Win Friends and Influence People", "Dale Carnegie", "9780671027032", 299, 90, 28, False, "https://images.unsplash.com/photo-1512820790803-83ca734da794?auto=format&fit=crop&w=600&q=80"),
                    ("Deep Work", "Cal Newport", "9781455586691", 499, 150, 16, False, "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?auto=format&fit=crop&w=600&q=80"),
                    ("The 5 AM Club", "Robin Sharma", "9789387944893", 399, 120, 20, False, "https://images.unsplash.com/photo-1506126613408-eca07ce68773?auto=format&fit=crop&w=600&q=80"),
                    ("Can't Hurt Me", "David Goggins", "9781544512280", 599, 180, 14, False, "https://images.unsplash.com/photo-1507842217343-583bb7270b66?auto=format&fit=crop&w=600&q=80"),
                    ("Make Your Bed", "William H. McRaven", "9781455570249", 350, 110, 18, False, "https://images.unsplash.com/photo-1495640388908-05fa85288e61?auto=format&fit=crop&w=600&q=80"),
                    ("The Power of Now", "Eckhart Tolle", "9781577314806", 399, 120, 17, False, "https://images.unsplash.com/photo-1510172951991-856a654063f9?auto=format&fit=crop&w=600&q=80"),
                ]
            },
            {
                "name": "Mystery & Thriller",
                "description": "Gripping crime, detective stories, suspense, psychological twists.",
                "image": "https://images.unsplash.com/photo-1509198397868-475647b2a1e5?auto=format&fit=crop&w=600&q=80",
                "books": [
                    ("Gone Girl", "Gillian Flynn", "9780307588371", 399, 120, 10, False, "https://images.unsplash.com/photo-1509198397868-475647b2a1e5?auto=format&fit=crop&w=600&q=80"),
                    ("The Da Vinci Code", "Dan Brown", "9780307474278", 450, 140, 14, False, "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?auto=format&fit=crop&w=600&q=80"),
                    ("And Then There Were None", "Agatha Christie", "9780062073488", 299, 90, 20, False, "https://images.unsplash.com/photo-1516979187457-637abb4f9353?auto=format&fit=crop&w=600&q=80"),
                    ("Angels & Demons", "Dan Brown", "9781416524793", 450, 140, 12, False, "https://images.unsplash.com/photo-1509198397868-475647b2a1e5?auto=format&fit=crop&w=600&q=80"),
                    ("The Girl with the Dragon Tattoo", "Stieg Larsson", "9780307949486", 499, 150, 8, False, "https://images.unsplash.com/photo-1544947950-fa07a98d237f?auto=format&fit=crop&w=600&q=80"),
                    ("Sherlock Holmes: The Complete Novels", "Arthur Conan Doyle", "9788129116635", 599, 180, 15, False, "https://images.unsplash.com/photo-1512820790803-83ca734da794?auto=format&fit=crop&w=600&q=80"),
                    ("The Girl on the Train", "Paula Hawkins", "9781594633669", 399, 120, 11, False, "https://images.unsplash.com/photo-1495640388908-05fa85288e61?auto=format&fit=crop&w=600&q=80"),
                    ("Before I Go to Sleep", "S.J. Watson", "9780062060556", 350, 110, 9, False, "https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?auto=format&fit=crop&w=600&q=80"),
                    ("Shutter Island", "Dennis Lehane", "9780061999239", 420, 130, 7, False, "https://images.unsplash.com/photo-1509198397868-475647b2a1e5?auto=format&fit=crop&w=600&q=80"),
                    ("The Devotion of Suspect X", "Keigo Higashino", "9780312575236", 450, 140, 13, False, "https://images.unsplash.com/photo-1476275466078-4007374efbbe?auto=format&fit=crop&w=600&q=80"),
                ]
            },
            {
                "name": "Romance & Drama",
                "description": "Love stories, emotional journeys, relationship dynamics, and heart-tugging tales.",
                "image": "https://images.unsplash.com/photo-1474552226712-ac0f0961a954?auto=format&fit=crop&w=600&q=80",
                "books": [
                    ("It Ends with Us", "Colleen Hoover", "9781501110368", 399, 120, 20, False, "https://images.unsplash.com/photo-1474552226712-ac0f0961a954?auto=format&fit=crop&w=600&q=80"),
                    ("The Fault in Our Stars", "John Green", "9780525478812", 350, 110, 18, False, "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?auto=format&fit=crop&w=600&q=80"),
                    ("2 States: The Story of My Marriage", "Chetan Bhagat", "9788129115300", 250, 80, 25, False, "https://images.unsplash.com/photo-1544947950-fa07a98d237f?auto=format&fit=crop&w=600&q=80"),
                    ("Me Before You", "Jojo Moyes", "9780143124542", 399, 120, 12, False, "https://images.unsplash.com/photo-1474552226712-ac0f0961a954?auto=format&fit=crop&w=600&q=80"),
                    ("The Notebook", "Nicholas Sparks", "9780446605236", 320, 100, 15, False, "https://images.unsplash.com/photo-1516979187457-637abb4f9353?auto=format&fit=crop&w=600&q=80"),
                    ("Normal People", "Sally Rooney", "9781984822178", 450, 140, 9, False, "https://images.unsplash.com/photo-1512820790803-83ca734da794?auto=format&fit=crop&w=600&q=80"),
                    ("Outlander", "Diana Gabaldon", "9780440212560", 599, 180, 6, False, "https://images.unsplash.com/photo-1495640388908-05fa85288e61?auto=format&fit=crop&w=600&q=80"),
                    ("The Seven Husbands of Evelyn Hugo", "Taylor Jenkins Reid", "9781501161933", 499, 150, 14, False, "https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?auto=format&fit=crop&w=600&q=80"),
                    ("Half Girlfriend", "Chetan Bhagat", "9788129135728", 250, 80, 22, False, "https://images.unsplash.com/photo-1476275466078-4007374efbbe?auto=format&fit=crop&w=600&q=80"),
                    ("Wish I Could Tell You", "Durjoy Datta", "9780143446621", 299, 90, 17, False, "https://images.unsplash.com/photo-1474552226712-ac0f0961a954?auto=format&fit=crop&w=600&q=80"),
                ]
            }
        ]

        total_books_created = 0
        total_categories_created = 0

        for cat_item in categories_data:
            cat, created = Category.objects.get_or_create(
                name=cat_item["name"],
                defaults={
                    "description": cat_item["description"],
                    "image": None
                }
            )
            if created:
                total_categories_created += 1

            for title, author, isbn, price, rent_price, stock, is_acad, cover_url in cat_item["books"]:
                b, b_created = Book.objects.get_or_create(
                    isbn=isbn,
                    defaults={
                        "title": title,
                        "author": author,
                        "category": cat,
                        "description": f"'{title}' by {author} is one of the most widely read and highly acclaimed books in {cat.name}.",
                        "price": price,
                        "rent_price_per_month": rent_price,
                        "stock_quantity": stock,
                        "is_academic": is_acad,
                        "is_available_for_buy": True,
                        "is_available_for_rent": True,
                        "cover_url": cover_url
                    }
                )
                if b_created:
                    total_books_created += 1

        self.stdout.write(self.style.SUCCESS(f"Seeding completed successfully!"))
        self.stdout.write(self.style.SUCCESS(f"Categories created/verified: {Category.objects.count()}"))
        self.stdout.write(self.style.SUCCESS(f"Books created/verified: {Book.objects.count()}"))
