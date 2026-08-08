from django.shortcuts import render, redirect
from .models import Post, Comment


def community_home(request):

    # Like button
    if request.method == 'POST' and request.POST.get('action') == 'like':
        post_id = request.POST.get('post_id')

        post = Post.objects.get(id=post_id)
        post.likes += 1
        post.save()

        return redirect('community_home')


    # Add comment
    if request.method == 'POST' and request.POST.get('action') == 'comment':
        post_id = request.POST.get('post_id')
        author = request.POST.get('comment_author')
        content = request.POST.get('comment_content')

        if author and content:
            post = Post.objects.get(id=post_id)

            Comment.objects.create(
                post=post,
                author=author,
                content=content
            )

        return redirect('community_home')


    # Create new post
    if request.method == 'POST':
        author = request.POST.get('author')
        content = request.POST.get('content')

        if author and content:
            Post.objects.create(
                author=author,
                content=content
            )

        return redirect('community_home')


    # Display posts
    posts = Post.objects.order_by('-created_at')

    return render(
        request,
        'analytics/community/community.html',
        {'posts': posts}
    )