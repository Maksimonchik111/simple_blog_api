from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import Post, Comment
from .serializers import PostListSerializer, PostDetailSerializer, PostValidateSerializer, CommentSerializer,CommentValidateSerializer
from rest_framework.permissions import IsAuthenticated, AllowAny
from .permissions import IsAuthorOrReadOnly
from collections import OrderedDict
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response


class CustomTotalPagination(PageNumberPagination):
    def get_paginated_response(self, data):
        return Response(OrderedDict([
            ('total', self.page.paginator.count),
            ('next', self.get_next_link()),
            ('previous', self.get_previous_link()),
            ('results', data)
        ]))

class PostListCreateAPIView(ListCreateAPIView):
    queryset = Post.objects.filter(is_published=True)

    pagination_class = CustomTotalPagination

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return PostListSerializer
        return PostValidateSerializer

    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsAuthenticated()]
        return [AllowAny()]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

class PostDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    lookup_field = 'id'

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return PostDetailSerializer
        return PostValidateSerializer

    permission_classes = [IsAuthorOrReadOnly]


class CommentListCreateAPIView(ListCreateAPIView):
    def get_queryset(self):
        post_id = self.kwargs.get('id')
        return Comment.objects.filter(post_id=post_id, is_approved=True)

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return CommentSerializer
        return CommentValidateSerializer

    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsAuthenticated()]
        return [AllowAny()]

    def perform_create(self, serializer):
        post_id = self.kwargs.get('id')
        serializer.save(author=self.request.user, post_id=post_id)