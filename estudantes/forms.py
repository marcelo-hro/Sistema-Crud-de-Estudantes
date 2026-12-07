from django import forms
from estudantes.models import Estudante

class EstudanteForm(forms.ModelForm):
    class Meta:
        model = Estudante
        fields = '__all__'
        widgets = {
            'senha': forms.PasswordInput(render_value=True),
        }
         



    def __init__(self, *args, **kwargs):
        super(EstudanteForm, self).__init__(*args, **kwargs)
        for visible in self.visible_fields():
            visible.field.widget.attrs['class'] = 'form-control'   
