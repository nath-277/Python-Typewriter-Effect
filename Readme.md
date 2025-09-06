# Animated Typewriter Effect

This Python script prints any target string in a unique "typewriter effect" style, revealing each character by cycling through all possible letters and supported symbols until the correct one is reached. Each step is printed vertically, showing the progressive build-up of the target word or phrase.

## Features

- Supports uppercase letters, spaces, and a wide range of symbols.
- Customizable delay between each character reveal.
- Easily change the target string to animate any message.

## How It Works

For each character in the target string, the script cycles through all possible characters (`A-Z`, space, and symbols) and prints the current attempt. When the correct character is reached, it moves to the next character, building the string step by step.

## Example Output

For the target `"HELLO WORLD!!!"`:

```
H
HE
HEL
HELL
HELLO
HELLO 
HELLO W
HELLO WO
HELLO WOR
HELLO WORL
HELLO WORLD
HELLO WORLD!
HELLO WORLD!!
HELLO WORLD!!!
```

## Usage

1. Make sure you have Python installed.
2. Edit the `target` variable in `index.py` to your desired message.
3. Run the script:

   ```bash
   python index.py
   ```

## Customization

- **Delay:** Adjust the `time.sleep(0.01)` value for faster or slower animation.
- **Symbols:** Add or remove symbols in the `symbols` list as needed.

## License

MIT License