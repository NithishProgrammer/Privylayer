import privylayer as pl

Text = "My name is Nithish and my Aadhaar number is 984642635387"
masked_text, context, seen = pl.mask(Text)

un = pl.unmask(masked_text , context)

print(un)