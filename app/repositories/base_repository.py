from app.extensions.db import db

class BaseRepository:
    def __init__(self, model):
        self.model = model

    def create(self, **kwargs):
        instance = self.model(**kwargs)
        db.session.add(instance)
        db.session.commit()
        return instance

    def get_by_id(self, id):
        return self.model.query.get(id)

    def get_all(self):
        return self.model.query.all()

    def update(self, id, **kwargs):
        instance = self.model.query.get(id)
        if instance:
            for key, value in kwargs.items():
                setattr(instance, key, value)
            db.session.commit()
        return instance

    def delete(self, id):
        instance = self.model.query.get(id)
        if instance:
            db.session.delete(instance)
            db.session.commit()
        return instance

    def filter_by(self, **kwargs):
        return self.model.query.filter_by(**kwargs).all()

    def first_or_create(self, defaults=None, **kwargs):
        instance = self.model.query.filter_by(**kwargs).first()
        if instance:
            return instance, False
        else:
            params = dict((k, v) for k, v in kwargs.items() if '__' not in k)
            if defaults:
                params.update(defaults)
            instance = self.model(**params)
            db.session.add(instance)
            db.session.commit()
            return instance, True