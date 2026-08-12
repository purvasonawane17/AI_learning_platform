from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .models import Post, Comment


@login_required
def community_home(request):

    # Like a post
    if request.method == "POST" and request.POST.get("action") == "like":

        post_id = request.POST.get("post_id")

        post = get_object_or_404(Post, id=post_id)

        post.likes += 1
        post.save()

        return redirect("community_home")

    # Add comment
    if request.method == "POST" and request.POST.get("action") == "comment":

        post_id = request.POST.get("post_id")
        content = request.POST.get("comment_content", "").strip()

        if content:

            post = get_object_or_404(Post, id=post_id)

            Comment.objects.create(
                post=post,
                author=request.user.username,
                content=content
            )

        return redirect("community_home")

    # Create new post
    if request.method == "POST" and request.POST.get("action") == "post":

        content = request.POST.get("content", "").strip()

        if content:

            Post.objects.create(
                author=request.user.username,
                content=content
            )

        return redirect("community_home")

    # Display posts
    posts = Post.objects.prefetch_related("comments").order_by("-created_at")

    return render(
        request,
        "community.html",
        {
            "posts": posts
        }
    )