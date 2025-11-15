# cl_mg/forms.py
from django import forms
from .models import Profile, Delegation, Governorate
# NEW IMPORTS FOR CRISPY FORMS
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Button, Div, Row, Column 

class ClientForm(forms.ModelForm):
    # Explicit delegation field for dynamic loading
    delegation = forms.ModelChoiceField(
        queryset=Delegation.objects.none(),
        empty_label="--- Select Delegation ---",
        required=True
    )

    class Meta:
        model = Profile
        exclude = ('user',) 
        fields = [
            'full_name', 'cin', 'client_code', 'first_name', 
            'last_name', 'email', 'gsm', 'telephone', 
            'address', 'governorate', 'delegation', 'postal_code'
        ]
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
            'governorate': forms.Select(attrs={'onchange': 'loadDelegations(this.value);', 'id': 'id_governorate'}),
            'delegation': forms.Select(attrs={'id': 'id_delegation'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Preserve original logic for Delegation field queryset
        self.fields['delegation'].queryset = Delegation.objects.none()

        if self.instance.pk and self.instance.governorate:
            self.fields['delegation'].queryset = self.instance.governorate.delegations.all()
        elif self.data.get('governorate'):
            try:
                governorate_id = self.data.get('governorate')
                governorate = Governorate.objects.get(pk=governorate_id)
                self.fields['delegation'].queryset = governorate.delegations.all()
            except Governorate.DoesNotExist:
                pass
        
        # --- CRISPY FORMS SETUP ---
        self.helper = FormHelper()
        self.helper.form_tag = False # Keep the <form> tag in the template
        self.helper.form_class = 'form-horizontal'
        self.helper.label_class = 'col-lg-3'
        self.helper.field_class = 'col-lg-9'
        self.helper.attrs = {'novalidate': 'novalidate'}


        self.helper.layout = Layout(
            # Full name and CIN on one row
            Row(
                Column('full_name', css_class='col-md-6 mb-0'),
                Column('cin', css_class='col-md-6 mb-0'),
                css_class='g-3'
            ),
            # Client code, First name, Last name on one row
            Row(
                Column('client_code', css_class='col-md-4 mb-0'),
                Column('first_name', css_class='col-md-4 mb-0'),
                Column('last_name', css_class='col-md-4 mb-0'),
                css_class='g-3'
            ),
            'email',
            # GSM and Telephone on one row
            Row(
                Column('gsm', css_class='col-md-6 mb-0'),
                Column('telephone', css_class='col-md-6 mb-0'),
                css_class='g-3'
            ),
            'address', # Full width textarea
            # Governorate and Delegation on one row
            Row(
                Column('governorate', css_class='col-md-6 mb-0'),
                Column('delegation', css_class='col-md-6 mb-0'),
                css_class='g-3'
            ),
            'postal_code',
            
            # The buttons are removed from the FormHelper here. 
            # We will use the manual button code already in the HTML to keep the custom styling and alignment.
        )