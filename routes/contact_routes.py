from flask import Blueprint, request, jsonify
from dao.contact_dao import ContactDAO
from models.contact import Contact

contact_bp = Blueprint('contacts', __name__)
dao = ContactDAO()

@contact_bp.route('/contacts', methods=['GET'])
def get_contacts():
    return jsonify(dao.get_all())

@contact_bp.route('/contacts/<int:id>', methods=['GET'])
def get_contact(id):
    contact = dao.get_by_id(id)
    return jsonify(contact) if contact else ('Not Found', 404)

@contact_bp.route('/contacts', methods=['POST'])
def create_contact():
    data = request.json
    contact = Contact(name=data['name'], email=data['email'], phone=data['phone'])
    new_id = dao.create(contact)
    return jsonify({'id': new_id}), 201

@contact_bp.route('/contacts/<int:id>', methods=['PUT'])
def update_contact(id):
    data = request.json
    contact = Contact(id=id, name=data['name'], email=data['email'], phone=data['phone'])
    dao.update(contact)
    return jsonify({'message': 'Updated successfully'})

@contact_bp.route('/contacts/<int:id>', methods=['DELETE'])
def delete_contact(id):
    dao.delete(id)
    return jsonify({'message': 'Deleted successfully'})