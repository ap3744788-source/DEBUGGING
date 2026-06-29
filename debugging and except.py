def divided_number_exception_hadling_complex(a,b):
    try:
        result = a / b
        return result
    except ZeroDivisionError as e:
        print(f"error: {e}")
        return None
    
result = divided_number_exception_hadling_complex(5,4)
print(f"result: {result}")
