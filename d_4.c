#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAX_SIZE 100

typedef struct 
  {
     char elements[MAX_SIZE];
     int size;
  } Set;

int contains(Set *set, char value) {
    for (int i = 0; i < set->size; i++) {
        if (set->elements[i] == value)
            return 1;
    }
    return 0;
}

int main() {
  // char origin[] = "roygbv";
  char *candidate = (char *) malloc(MAX_SIZE * sizeof(char));  // initialized at run time with dynamically allocated memory
  char s[] = "rgbrgbrgbr";  // initialized at compile time
  int s_length = strlen(s);//sizeof(s) / sizeof(char);
  Set set = {};
  set.size = 0;
  char w ='?';

  for (int i=0; i<s_length; i++) {
    printf("%c", s[i]);
    if (contains(&set, s[i]) == 0) {      
      set.elements[set.size] = s[i];
      set.size++;
    }
  }
  int uniq = set.size;
  printf("%d", uniq);
  printf("%s", "---------");
  for (int i=0; i < uniq; i++)
    {
      candidate[i] = w;
    }

  for (int i = 0; i < s_length; i++) {
    if(s[i] == w) continue;
    int m = i%uniq;
    if (candidate[m] == s[i]) continue;
    if (candidate[m] == w ){
      candidate[m] = s[i];
      continue;
    }
    if (candidate[m] != s[i]) {
      candidate[uniq]=s[i];
      uniq++;
    }
  }
  
  printf("%s", candidate);
  free(candidate);
}


