# Among the first 682 thousand square numbers, what is the sum of all the odd squares?

y = [i ** 2 for i in range(1, 682001)]
z = [j for j in y if j % 2 == 1]
sum_odd_squares = sum(z)

print( f'len {len(z)} sum {sum_odd_squares}' )
