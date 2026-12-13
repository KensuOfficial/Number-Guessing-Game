using System;

namespace numberGuess;

class Game
{
   public static void Main(string[] args)
   {
      Random rnd = new Random();
      int secretNumber = rnd.Next(1,11);
      int maxAttempts = 3;
      int attempts = 0;
      int guess = 0;

      Console.WriteLine("Welcome to Number Guessing Game!");
      Console.WriteLine("I'm thinking of a number between 1 and 10");
      Console.WriteLine("You have 3 Chances to guess the correct number.");
      Console.WriteLine();


      while (attempts < maxAttempts)
      {
         Console.Write("Enter your Guess: ");
         while (!int.TryParse(Console.ReadLine(), out guess) || guess < 1 || guess > 10)
         {
            Console.WriteLine("Invalid Input. Please input a whole number between 1 and 10.");
            Console.Write("Enter your Guess: ");
            continue;
         }
         attempts +=1;
         
         if (guess < secretNumber)
         {
            Console.WriteLine("Higher.");
         }
         else if (guess > secretNumber)
         {
            Console.WriteLine("Lower.");
         }
         else
         {
            Console.WriteLine($"Congratulations you guessed the {secretNumber} in {attempts} attempts.");
            break;
         }
      }
      if (guess != secretNumber)
      {
         Console.WriteLine($"Game OVER! The secret number was {secretNumber}");
      }
   }
}