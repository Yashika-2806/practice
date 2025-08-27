prices=[7,1,5,3,6,4]
mi=min(prices)
ind=prices.index(mi)
new=prices[ind:len(prices)]
for i in new:
        ma=max(new)
        profit=ma-mi
print("The profit is", profit)