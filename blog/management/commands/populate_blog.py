# blog/management/commands/populate_blog.py
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from blog.models import Category, Post, Comment
from django.utils import timezone
from django.utils.text import slugify
import random

class Command(BaseCommand):
    help = 'Populate blog with sample data'

    def handle(self, *args, **options):
        users = []
        for i in range(1, 4):
            username = f'user{i}'
            user, created = User.objects.get_or_create(
                username=username,
                defaults={'email': f'{username}@example.com'}
            )
            if created:
                user.set_password('password123')
                user.save()
            users.append(user)

        categories = []
        cat_names = ['Technology', 'Science', 'Health', 'Travel', 'Lifestyle']
        for name in cat_names:
            cat, _ = Category.objects.get_or_create(
                name=name,
                defaults={'description': f'Articles about {name.lower()}'}
            )
            categories.append(cat)

        post_titles = [
            "The Future of AI", "Quantum Computing Explained", "Healthy Habits for Developers",
            "Top Travel Destinations 2025", "How to Learn Django Fast", "Why Sleep Matters",
            "Building REST APIs", "The Science of Happiness", "Web Performance Tips",
            "Remote Work Best Practices", "Climate Change and Tech", "Machine Learning Basics",
            "Mindfulness for Coders", "Docker for Beginners", "Open Source Contributions",
            "Cybersecurity Essentials", "Python vs JavaScript", "Building a Personal Brand",
            "The Ethics of AI", "How to Write Clean Code"
        ]

        posts = []
        for i, title in enumerate(post_titles):
            author = random.choice(users)
            category = random.choice(categories)
            content = f"Sample content for '{title}'. This is a long article about {category.name.lower()}. " * 10
            excerpt = f"Brief summary of '{title}' — key takeaways and insights."
            status = 'published' if i < 18 else 'draft'  
            post = Post.objects.create(
                title=title,
                slug=slugify(title),
                author=author,
                category=category,
                content=content,
                excerpt=excerpt,
                status=status,
                views_count=random.randint(10, 500)
            )
            if status == 'published':
                post.published_at = timezone.now() - timezone.timedelta(days=random.randint(1, 30))
                post.save()
            posts.append(post)

        comments = []
        for i in range(50):
            post = random.choice(posts[:18])  
            author = random.choice(users)
            content = f"This is comment #{i+1} on '{post.title}'. Great article!"
            is_approved = random.choice([True, True, True, False])  
            parent = None
            if i > 10 and random.random() < 0.2 and comments:
                parent = random.choice(comments)
            comment = Comment.objects.create(
                post=post,
                author=author,
                content=content,
                parent=parent,
                is_approved=is_approved
            )
            comments.append(comment)

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created:\n'
                f'- {len(users)} users\n'
                f'- {len(categories)} categories\n'
                f'- {len(posts)} posts ({len([p for p in posts if p.status == "published"])}) published)\n'
                f'- {len(comments)} comments'
            )
        )