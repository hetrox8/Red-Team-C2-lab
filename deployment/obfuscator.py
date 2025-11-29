import random
import string
import base64
import zlib
import re

class AdvancedObfuscator:
    def __init__(self, obfuscation_level="medium"):
        self.obfuscation_level = obfuscation_level
        self.used_names = set()
        
    def generate_random_name(self, length=8):
        """Generate random variable/function names"""
        while True:
            name = ''.join(random.choices(string.ascii_lowercase, k=length))
            if name not in self.used_names and not name[0].isdigit():
                self.used_names.add(name)
                return name
    
    def obfuscate_variables(self, code):
        """Obfuscate variable names in the code"""
        # Find all variable assignments
        variable_pattern = r'\b([a-z_][a-z0-9_]*)\s*='
        variables = set(re.findall(variable_pattern, code, re.IGNORECASE))
        
        # Exclude Python keywords and built-ins
        python_keywords = {
            'def', 'class', 'import', 'from', 'as', 'if', 'else', 'elif',
            'for', 'while', 'try', 'except', 'finally', 'with', 'return',
            'print', 'exec', 'eval', 'self', 'True', 'False', 'None'
        }
        
        variables = variables - python_keywords
        
        # Replace variable names
        replacement_map = {}
        for var in variables:
            replacement_map[var] = self.generate_random_name()
        
        # Perform replacements
        for old_name, new_name in replacement_map.items():
            code = re.sub(r'\b' + re.escape(old_name) + r'\b', new_name, code)
        
        return code
    
    def obfuscate_functions(self, code):
        """Obfuscate function names"""
        function_pattern = r'def\s+([a-z_][a-z0-9_]*)\s*\('
        functions = set(re.findall(function_pattern, code, re.IGNORECASE))
        
        replacement_map = {}
        for func in functions:
            if not func.startswith('__'):  # Don't obfuscate magic methods
                replacement_map[func] = self.generate_random_name(10)
        
        for old_name, new_name in replacement_map.items():
            code = re.sub(r'\b' + re.escape(old_name) + r'\b', new_name, code)
        
        return code
    
    def encode_strings(self, code):
        """Encode string literals with base64"""
        string_pattern = r'("(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\')'
        
        def encode_match(match):
            original_string = match.group(0)
            string_content = original_string[1:-1]  # Remove quotes
            
            # Don't encode very short strings or format strings
            if len(string_content) < 3 or '{}' in string_content or '%' in string_content:
                return original_string
            
            try:
                encoded = base64.b64encode(string_content.encode()).decode()
                return f'base64.b64decode("{encoded}").decode()'
            except:
                return original_string
        
        return re.sub(string_pattern, encode_match, code)
    
    def compress_code(self, code):
        """Compress code and encode as base64"""
        compressed = zlib.compress(code.encode())
        encoded = base64.b64encode(compressed).decode()
        
        decompressor = f"""
import zlib, base64
exec(zlib.decompress(base64.b64decode("{encoded}")).decode())
"""
        return decompressor
    
    def add_junk_code(self, code):
        """Add meaningless code that doesn't affect execution"""
        junk_templates = [
            "_{0} = {1}\n",
            "if False:\n    {0} = '{1}'\n",
            "for _ in range(0):\n    {0} = {1}\n",
            "while False:\n    {0} = '{1}'\n    break\n"
        ]
        
        lines = code.split('\n')
        new_lines = []
        
        for line in lines:
            new_lines.append(line)
            # Add junk after every 3-5 real lines
            if random.random() < 0.2 and line.strip() and not line.strip().startswith('#'):
                junk_var = self.generate_random_name()
                junk_value = random.randint(1, 1000)
                junk_template = random.choice(junk_templates)
                junk_line = junk_template.format(junk_var, junk_value)
                new_lines.append(junk_line)
        
        return '\n'.join(new_lines)
    
    def obfuscate_imports(self, code):
        """Obfuscate import statements"""
        # Convert "import x" to "__import__('x')"
        def replace_import(match):
            module_name = match.group(1)
            return f"{match.group(2)} = __import__('{module_name}')"
        
        code = re.sub(r'import\s+([a-zA-Z0-9_]+)(?:\s+as\s+([a-zA-Z0-9_]+))?', 
                     replace_import, code)
        
        # Convert "from x import y" to dynamic imports
        def replace_from_import(match):
            module_name = match.group(1)
            import_name = match.group(2)
            alias = match.group(3) or import_name
            return f"{alias} = __import__('{module_name}').{import_name}"
        
        code = re.sub(r'from\s+([a-zA-Z0-9_.]+)\s+import\s+([a-zA-Z0-9_]+)(?:\s+as\s+([a-zA-Z0-9_]+))?',
                     replace_from_import, code)
        
        return code
    
    def split_strings(self, code):
        """Split strings into multiple parts and concatenate"""
        string_pattern = r'("(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\')'
        
        def split_string(match):
            original_string = match.group(0)
            string_content = original_string[1:-1]
            
            if len(string_content) < 5:
                return original_string
            
            # Split into 2-4 random parts
            num_parts = random.randint(2, 4)
            parts = []
            remaining = string_content
            
            for i in range(num_parts - 1):
                split_point = random.randint(1, len(remaining) - 1)
                parts.append(remaining[:split_point])
                remaining = remaining[split_point:]
            
            parts.append(remaining)
            
            # Create concatenation expression
            concatenated = " + ".join([f'"{part}"' for part in parts])
            return concatenated
        
        return re.sub(string_pattern, split_string, code)
    
    def add_decoy_functions(self, code):
        """Add decoy functions that look real but do nothing"""
        decoy_functions = [
            """
def {name}():
    \"\"\"System utility function\"\"\"
    return {random_num}
""",
            """
def {name}(param1, param2=None):
    \"\"\"Configuration helper\"\"\"
    if param2:
        return param1 + param2
    return param1 * {random_num}
""",
            """
class {name}:
    \"\"\"Data processor class\"\"\"
    def __init__(self):
        self.value = {random_num}
    
    def process(self, data):
        return data + self.value
"""
        ]
        
        # Add 2-4 decoy functions at the beginning
        num_decoys = random.randint(2, 4)
        decoy_code = []
        
        for i in range(num_decoys):
            template = random.choice(decoy_functions)
            func_name = self.generate_random_name(10)
            random_num = random.randint(1, 1000)
            decoy_code.append(template.format(name=func_name, random_num=random_num))
        
        return '\n'.join(decoy_code) + '\n' + code
    
    def obfuscate_numbers(self, code):
        """Obfuscate numeric literals"""
        number_pattern = r'\b(\d+)\b'
        
        def obfuscate_number(match):
            num = int(match.group(0))
            # Represent numbers as arithmetic expressions
            operations = [
                f"{num + random.randint(1,10)} - {random.randint(1,10)}",
                f"{num * random.randint(2,5)} // {random.randint(2,5)}",
                f"len('{'x' * num}')",
                f"int('{num}')"
            ]
            return random.choice(operations)
        
        return re.sub(number_pattern, obfuscate_number, code)
    
    def full_obfuscation(self, code):
        """Apply all obfuscation techniques"""
        print("[+] Starting code obfuscation...")
        
        # Step 1: Add decoy functions
        if self.obfuscation_level in ["medium", "high"]:
            code = self.add_decoy_functions(code)
            print("  [+] Added decoy functions")
        
        # Step 2: Obfuscate imports
        if self.obfuscation_level in ["high"]:
            code = self.obfuscate_imports(code)
            print("  [+] Obfuscated imports")
        
        # Step 3: Obfuscate variable names
        code = self.obfuscate_variables(code)
        print("  [+] Obfuscated variable names")
        
        # Step 4: Obfuscate function names
        code = self.obfuscate_functions(code)
        print("  [+] Obfuscated function names")
        
        # Step 5: Encode strings
        if self.obfuscation_level in ["medium", "high"]:
            code = self.encode_strings(code)
            print("  [+] Encoded strings")
        
        # Step 6: Split strings
        if self.obfuscation_level in ["high"]:
            code = self.split_strings(code)
            print("  [+] Split strings")
        
        # Step 7: Obfuscate numbers
        if self.obfuscation_level in ["high"]:
            code = self.obfuscate_numbers(code)
            print("  [+] Obfuscated numbers")
        
        # Step 8: Add junk code
        if self.obfuscation_level in ["medium", "high"]:
            code = self.add_junk_code(code)
            print("  [+] Added junk code")
        
        # Step 9: Final compression (high level only)
        if self.obfuscation_level == "high":
            code = self.compress_code(code)
            print("  [+] Applied final compression")
        
        print("[+] Obfuscation complete!")
        return code

# Quick testing
if __name__ == "__main__":
    sample_code = """
import os
def test_function():
    host = "192.168.1.100"
    port = 8443
    return host + ":" + str(port)
"""
    
    obfuscator = AdvancedObfuscator("high")
    result = obfuscator.full_obfuscation(sample_code)
    print("\nObfuscated Result:")
    print(result)