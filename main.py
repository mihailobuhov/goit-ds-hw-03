from pymongo import MongoClient
from bson.objectid import ObjectId
import pprint

client = MongoClient("mongodb://localhost:27017/")
db = client["cats_db"]
collection = db["cats"]

def create_cat(name, age, features):
    try:
        cat = {"name": name, "age": age, "features": features}
        result = collection.insert_one(cat)
        print("Кіт створений з ID:", result.inserted_id)
    except Exception as e:
        print("Помилка при створенні:", e)

def read_all_cats():
    try:
        for cat in collection.find():
            pprint.pprint(cat)
    except Exception as e:
        print("Помилка при читанні:", e)

def read_cat_by_name(name):
    try:
        cat = collection.find_one({"name": name})
        if cat:
            pprint.pprint(cat)
        else:
            print("Кіт не знайдений.")
    except Exception as e:
        print("Помилка при пошуку:", e)

def update_cat_age(name, new_age):
    try:
        result = collection.update_one({"name": name}, {"$set": {"age": new_age}})
        print("Оновлено:", result.modified_count)
    except Exception as e:
        print("Помилка при оновленні віку:", e)

def add_feature(name, new_feature):
    try:
        result = collection.update_one({"name": name}, {"$addToSet": {"features": new_feature}})
        print("Оновлено:", result.modified_count)
    except Exception as e:
        print("Помилка при додаванні характеристики:", e)

def delete_cat(name):
    try:
        result = collection.delete_one({"name": name})
        print("Видалено:", result.deleted_count)
    except Exception as e:
        print("Помилка при видаленні:", e)

def delete_all_cats():
    try:
        result = collection.delete_many({})
        print("Усі коти видалені:", result.deleted_count)
    except Exception as e:
        print("Помилка при очищенні:", e)

if __name__ == "__main__":
    create_cat("barsik", 3, ["ходить в капці", "дає себе гладити", "рудий"])
    read_all_cats()
    read_cat_by_name("barsik")
    update_cat_age("barsik", 4)
    add_feature("barsik", "любить м’ясо")
    delete_cat("barsik")
    delete_all_cats()
