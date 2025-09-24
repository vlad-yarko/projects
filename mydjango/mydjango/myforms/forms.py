from django import forms


class VasyaForm(forms.Form):
    def clean_email(self):
        email = self.cleaned_data['email']
        if email.endswith('@test.com'):
            raise forms.ValidationError(
                "Тестові email адреси заборонені"
            )
        return email
    
    def clean_motivation_list(self):
        motivation_list = self.cleaned_data["motivation_list"]
        if len(motivation_list) < 50:
            raise forms.ValidationError("Bad motivation list")
        return motivation_list
    
    EXPERIENCE_CHOICES = [
        ("no", "no"),
        ("base", "base"),
        ("average", "average")
    ]
    
    email = forms.EmailField(required=True, label="email")
    age = forms.IntegerField(min_value=14, max_value=18, required=True, label="age")
    experience = forms.ChoiceField(
        choices=EXPERIENCE_CHOICES,
        required=True,
        label="experience"
    )
    motivation_list = forms.CharField(widget=forms.Textarea, required=True, label="motivation")
    conditions = forms.BooleanField(required=True, label="conditions")
    
