#include <fcntl.h>
#include <stdio.h>
#include <unistd.h>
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

int barcode(char *s) {
  char *candidate = malloc(strlen(s) + 1);  // initialized at run time with dynamically allocated memory
  // char *s = "??vy";  // initialized at compile time
  int s_length = strlen(s);//sizeof(s) / sizeof(char);
  Set set = {};
  set.size = 0;
  char w ='?';
  int rep = 1;

  for (int i=0; i<s_length; i++) {
    // printf("%c", s[i]);
    if(s[i]==w) continue;
    if (contains(&set, s[i]) == 0) {      
      set.elements[set.size] = s[i];
      set.size++;
    }
  }

  if(set.size == 0)  return 1;

  int uniq = set.size;
 
  printf("\n");
  printf("%d", uniq);
  printf("\n");
 
  while( rep == 1) {
    rep = 0;
    // start again from scratch if previous fills were wrong
    for (int i=0; i < uniq; i++)  { 
      candidate[i] = w;
    }
    for (int i = 0; i < s_length; i++) {
      if(s[i] == w) continue;
      int m = i%uniq;
      if (candidate[m] == s[i]) continue;
      if (candidate[m] == w ) {
        candidate[m] = s[i];
        continue;
      }
      if (candidate[m] != s[i]) {        
        candidate[uniq]=w;
        uniq++;
        rep=1;
        break;
      }
    }
    set.size = 0;
  }
  candidate[uniq] = '\0';
  printf("%s", candidate);
  printf("\n");
  long len = strlen(candidate);
  printf("Length: %ld\n", len);
  free(candidate);  
  return len;
}

// int main(void) {
//   FILE *file = fopen("4.txt", "r");
//   if (file == NULL) {
//     perror("didn't open");
//     exit(-1);
//   }
//   int sum = 0;
//   char line[MAX_SIZE];
//   while (fgets(line, sizeof line, file) != NULL) {
//     line[strcspn(line, "\r\n")] = '\0';
//     printf("%s", "---------");
//     printf("\n");
//     printf("%s",line);    
//     printf("\n"); 
//     sum += barcode(line);
//   }
//   fclose(file);
//   printf("%d", sum);
//   printf("%s", "---------");
//   printf("\n"); 
//   return 1;
// }

int main(void) {
    FILE *file = fopen("4.txt", "rb");
    if (file == NULL) {
        perror("fopen");
        return 1;
    }

    /* Move to the end so that we can find the size with ftell */
    if (fseek(file, 0, SEEK_END) != 0) {
        perror("fseek");
        fclose(file);
        return 1;
    }

    long size = ftell(file);
    /* Move to the beginning so that we can call fread */
    if (size < 0 || fseek(file, 0, SEEK_SET) != 0) {
        perror("file size/seek");
        fclose(file);
        return 1;
    }

    char *text = malloc((size_t)size + 1);
    if (text == NULL) {
        perror("malloc");
        fclose(file);
        return 1;
    }

    size_t length = fread(text, 1, (size_t)size, file);
    if (ferror(file)) {
        perror("fread");
        free(text);
        fclose(file);
        return 1;
    }
    fclose(file);

    size_t out = 0;
    for (size_t i = 0; i < length; i++) {
        if (text[i] != '\n' && text[i] != '\r')
            text[out++] = text[i];
    }
    text[out] = '\0';

    /* Use text here. */
    printf("%d", barcode(text));
    free(text);
}



