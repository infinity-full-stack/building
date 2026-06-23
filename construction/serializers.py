from rest_framework import serializers
from .models import ConstructionCompany, Building, Comment


class ConstructionCompanySerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=255)
    founded_year = serializers.IntegerField()
    address = serializers.CharField(max_length=500)
    phone = serializers.CharField(max_length=20)
    email = serializers.EmailField()

    def create(self, validated_data):
        return ConstructionCompany.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.founded_year = validated_data.get('founded_year', instance.founded_year)
        instance.address = validated_data.get('address', instance.address)
        instance.phone = validated_data.get('phone', instance.phone)
        instance.email = validated_data.get('email', instance.email)
        instance.save()
        return instance


class BuildingSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    company = serializers.PrimaryKeyRelatedField(queryset=ConstructionCompany.objects.all())
    name = serializers.CharField(max_length=255)
    address = serializers.CharField(max_length=500)
    floors = serializers.IntegerField()
    built_year = serializers.IntegerField()
    area = serializers.FloatField()

    def create(self, validated_data):
        return Building.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.company = validated_data.get('company', instance.company)
        instance.name = validated_data.get('name', instance.name)
        instance.address = validated_data.get('address', instance.address)
        instance.floors = validated_data.get('floors', instance.floors)
        instance.built_year = validated_data.get('built_year', instance.built_year)
        instance.area = validated_data.get('area', instance.area)
        instance.save()
        return instance


class CommentSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    building = BuildingSerializer(read_only=True)
    building_id = serializers.PrimaryKeyRelatedField(
        queryset=Building.objects.all(), source='building', write_only=True
    )
    author = serializers.CharField(max_length=255)
    text = serializers.CharField()
    created_at = serializers.DateTimeField(read_only=True)

    def create(self, validated_data):
        return Comment.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.building = validated_data.get('building', instance.building)
        instance.author = validated_data.get('author', instance.author)
        instance.text = validated_data.get('text', instance.text)
        instance.save()
        return instance
