import pandas as pd 

df = pd.read_csv('transactions.csv')

class ExpenseCategorizer:
  def __init__(self):
    self.category_rules = {
      "Food" : ["MP**CARREF CARTAGENA II","MP**CARREF CARTA", "LIDL", "MERCADONA", "AB SERVICIOS", "MCDONALDS", "WAL-MART", "WM SUPERCENTER" ],
      "GAS" : ["CHEVRON", "EXXON", "SHELL", "BP", "SHELL OIL13192084013"],
      "Transportation" : ["Uber"]
    }
  
  def categorize(self, description):
    description = description.lower()
    for category, keywords in self.category_rules.items():
      for keyword in keywords:
        if keyword.lower() in description:
          return category
    return "Other"
  
  
  
sorter = ExpenseCategorizer()

result = sorter.categorize("SHELL OIL13192084013")
  
print(result)
    

