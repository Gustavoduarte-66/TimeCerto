from src import ma
from src.models import camisa_model
from marshmallow import fields

class CamisaSchema(ma.Schema):
    class Meta:
        model = camisa_model.Camisa
        fields = ('id', 'nome', 'tamanho', 'cor', 'preco', 'time')  

    nome = fields.Str(required=True)
    tamanho = fields.Str(required=True) 
    cor = fields.Str(required=True)
    preco = fields.Float(required=True) 
    time = fields.Str(required=True)    

   
        