from flask import Blueprint, request, jsonify
from app.database import init_db, add_item, get_items, delete_item, update_item, get_item_by_id, get_item_search

bp = Blueprint("wishlist", __name__)

@bp.route("/wishlist", methods = ["GET"])
def get_wishlist():
    items_type = request.args.get("type")
    status = request.args.get("status")
    search = request.args.get("search")

    if items_type or status or search:
        items = get_item_search(item_type=items_type, status=status, search=search)
    else:
        items = get_items()

    if not items:
        return jsonify({"message":"Not Found"}),404 
        
    return jsonify(items)

@bp.route("/items", methods = ["POST"])
def add_wishlist_items():
    data = request.get_json()

    if not data:
        return jsonify({"Error":"Request body must be valid json"}),400
    title = data.get("title")
    item_type = data.get("type")    
    status = data.get("status")
    rating= data.get("rating")

    if not title or not item_type:
        return jsonify({"Error":"Title and type are required"}), 400
    
    if item_type not in ("movie", "Book"):
        return jsonify({"error": "type must be 'movie' or 'book'"}), 400

    add_item(title , item_type, status=status, rating= rating)
    return jsonify({"message":"Item added successfully"}), 201

@bp.route("/wishlist/<int:item_id>", methods=["PUT"])
def update_wishlist(item_id):
    item = get_item_by_id(item_id)
    if item is None:
        return jsonify({"Error":f"Item with id {item_id} not found"}), 404
    
    data = request.get_json()
    status = data.get("status")
    rating = data.get("rating")

    update_item(item_id, status=status, rating=rating)
    return jsonify({"message":f"Item {item_id} updated successfully"})

@bp.route("/delete/<int:item_id>", methods = ["DELETE"])
def delete_wishlist_item(item_id):
    item = get_item_by_id(item_id)
    if item is None:
        return jsonify({"error": f"Item with id {item_id} not found"}), 404
    
    delete_item(item_id)
    return jsonify({"message": f"Item {item_id} deleted successfully"}) 
