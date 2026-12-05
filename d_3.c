// #define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <err.h>

int main() {
  FILE *stream;
  char *line = NULL; // if we pass a NULL buffer, one will be created with malloc
  size_t len = 0;
  ssize_t nread; //might be -1 if we get error from getline (EOF)
  int i = 0;
 
  typedef struct {
    int *positions; // Array containing positions of #
  } LineIfo;

  stream = fopen("./3.txt", "r");

  if (stream == NULL) {
    perror("fopen");
    exit(EXIT_FAILURE);
  }

  while((nread = getline(&line, &len, stream)) != -1) {
    LineIfo current = { calloc(len, sizeof *current.positions) };
    if (current.positions == NULL) {
      err(EXIT_FAILURE, "calloc");
    }
    // int count = 0;
    // fwrite(line, nread, 1, stdout); // line buffer content is overwritten on each iteration
    for (size_t i=0; line[i] != '\0'; i++) {
      if (line[i] == '#') {
        //count++;
        // int *p = realloc(current.positions, count*sizeof(int));
        // if (p == NULL) {
        //   err(EXIT_FAILURE, "malloc");
        // }
        // current.positions = p; // move to the reallocated
        // current.positions[count-1]=i;
        current.positions[i]=1;
      }
       printf("%d", current.positions[i]);
    }
    // for (int j = 0; j < count; j++) {
    //   printf("%d ", current.positions[j]);
    //}
    putchar('\n');

    free(current.positions); // must free
  }

  free(line); // free the created buffer
  fclose(stream);
  exit(EXIT_SUCCESS);

}

    