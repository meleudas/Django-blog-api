import pytest
from django.contrib.auth.models import User
from django.utils import timezone

from blog.models import Category, Post


@pytest.fixture
def user(db):
    return User.objects.create_user(username="testuser", password="testpass123")


@pytest.fixture
def category(db):
    return Category.objects.create(name="Technology", description="Tech articles")


@pytest.fixture
def published_post(user, category):
    return Post.objects.create(
        title="Published Post",
        author=user,
        category=category,
        content="This is a published post with enough content for reading time.",
        status="published",
        published_at=timezone.now(),
    )


@pytest.fixture
def draft_post(user, category):
    return Post.objects.create(
        title="Draft Post",
        author=user,
        category=category,
        content="This is a draft post.",
        status="draft",
    )


@pytest.mark.django_db
class TestPostListView:
    def test_returns_published_posts(self, api_client, published_post, draft_post):
        response = api_client.get("/api/posts/")
        assert response.status_code == 200
        assert response.data["count"] == 1
        assert response.data["results"][0]["title"] == "Published Post"

    def test_draft_not_in_list(self, api_client, draft_post):
        response = api_client.get("/api/posts/")
        assert response.status_code == 200
        assert response.data["count"] == 0


@pytest.mark.django_db
class TestPostDetailView:
    def test_returns_post_and_increments_views(self, api_client, published_post):
        assert published_post.views_count == 0
        response = api_client.get(f"/api/posts/{published_post.pk}/")
        assert response.status_code == 200
        assert response.data["title"] == "Published Post"
        published_post.refresh_from_db()
        assert published_post.views_count == 1


@pytest.mark.django_db
class TestCategoryListView:
    def test_returns_categories(self, api_client, category):
        response = api_client.get("/api/categories/")
        assert response.status_code == 200
        assert response.data["count"] >= 1
        assert response.data["results"][0]["name"] == "Technology"


@pytest.mark.django_db
class TestBlogStatisticsView:
    def test_returns_statistics(self, api_client, published_post):
        response = api_client.get("/api/statistics/")
        assert response.status_code == 200
        assert response.data["published_posts"] == 1
        assert response.data["draft_posts"] == 0


@pytest.mark.django_db
class TestMyPostsView:
    def test_requires_authentication(self, api_client, published_post):
        response = api_client.get("/api/my-posts/")
        assert response.status_code == 403

    def test_returns_user_posts(self, api_client, user, published_post, draft_post):
        api_client.force_authenticate(user=user)
        response = api_client.get("/api/my-posts/")
        assert response.status_code == 200
        assert response.data["count"] == 2


@pytest.mark.django_db
class TestJWTAuth:
    def test_obtain_token(self, api_client, user):
        response = api_client.post(
            "/api/auth/token/",
            {"username": "testuser", "password": "testpass123"},
            format="json",
        )
        assert response.status_code == 200
        assert "access" in response.data
        assert "refresh" in response.data

    def test_my_posts_with_jwt(self, api_client, user, published_post):
        token_response = api_client.post(
            "/api/auth/token/",
            {"username": "testuser", "password": "testpass123"},
            format="json",
        )
        api_client.credentials(HTTP_AUTHORIZATION=f"Bearer {token_response.data['access']}")
        response = api_client.get("/api/my-posts/")
        assert response.status_code == 200
        assert response.data["count"] == 1
