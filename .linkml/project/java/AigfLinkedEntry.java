package example;

/* metamodel_version: 1.12.0 */
/* version: v3 */
import java.net.URI;
import java.time.LocalDate;
import java.time.LocalTime;
import java.time.ZonedDateTime;
import java.util.List;
import lombok.*;

/**
  A citable item of a reference file, under an identifier that holds across the files.
**/
@Data
@EqualsAndHashCode(callSuper=false)
public class AigfLinkedEntry  {

  private URI entryId;
  private String referenceFile;
  private String lens;
  private AigfLinkedEntry successor;


}