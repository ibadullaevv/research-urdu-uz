from modeltranslation.translator import translator, TranslationOptions
from .models import Laboratory, Equipment, Staff

class LaboratoryTranslation(TranslationOptions):
    fields = ('name', 'description')

class EquipmentTranslation(TranslationOptions):
    fields = ('name', 'description')

class StaffTranslation(TranslationOptions):
    fields = ('position',)

translator.register(Laboratory, LaboratoryTranslation)
translator.register(Equipment, EquipmentTranslation)
translator.register(Staff, StaffTranslation)
