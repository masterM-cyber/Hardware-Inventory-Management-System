from django import forms
from .models import Product


class ProductForm(forms.ModelForm):

    def __init__(self, *args, user, **kwargs):

        super().__init__(*args, **kwargs)
        self.user = user

    class Meta:
        model = Product

        fields = [
            'name',
            'category',
            'purchase_price',
            'selling_price',
            'quantity',
            'minimum_stock'
        ]

    def clean_purchase_price(self):

        price = self.cleaned_data['purchase_price']

        if price < 0:
            raise forms.ValidationError(
                "Price cannot be negative."
            )

        return price

    def clean_selling_price(self):

        price = self.cleaned_data['selling_price']

        if price < 0:
            raise forms.ValidationError(
                "Price cannot be negative."
            )

        return price

    def clean(self):

        cleaned_data = super().clean()

        name = cleaned_data.get('name')
        category = cleaned_data.get('category')

        if name and category:

            products = Product.objects.filter(
                owner=self.user,
                name__iexact=name,
                category__iexact=category
            )

            if self.instance.pk:

                products = products.exclude(
                    pk=self.instance.pk
                )

            if products.exists():

                self.add_error(
                    'name',
                    'This product already exists in this category.'
                )

        return cleaned_data


class SaleForm(forms.Form):

    product = forms.ModelChoiceField(
        queryset=Product.objects.none(),
        empty_label="Select Product"
    )

    quantity = forms.IntegerField(
        min_value=1,
        label="Quantity"
    )

    def __init__(self, *args, user, **kwargs):

        super().__init__(*args, **kwargs)

        self.fields['product'].queryset = (
            Product.objects.filter(
                owner=user,
                quantity__gt=0
            ).order_by('name')
        )


SaleFormSet = forms.formset_factory(
    SaleForm,
    extra=0,
    min_num=1,
    validate_min=True,
    max_num=20,
    validate_max=True
)
class AddStockForm(forms.Form):

    quantity = forms.IntegerField(
        min_value=1,
        label="Quantity to Add"
    )