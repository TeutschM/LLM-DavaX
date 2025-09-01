book_summaries_dict = {
    "The Hobbit": (
        "Bilbo Baggins, un hobbit confortabil și fără aventuri, este luat prin surprindere "
        "atunci când este invitat într-o misiune de a recupera comoara piticilor păzită de dragonul Smaug. "
        "Pe parcursul călătoriei, el descoperă curajul și resursele interioare pe care nu știa că le are. "
        "Povestea este plină de creaturi fantastice, prietenii neașteptate și momente tensionate."
    ),
    "1984": (
        "Romanul lui George Orwell descrie o societate distopică aflată sub controlul total al statului. "
        "Oamenii sunt supravegheați constant de „Big Brother”, iar gândirea liberă este considerată crimă. "
        "Winston Smith, personajul principal, încearcă să reziste acestui regim opresiv. "
        "Este o poveste despre libertate, adevăr și manipulare ideologică."
    ),
    "To Kill a Mockingbird": (
        "Acțiunea se desfășoară în sudul Statelor Unite în anii 1930 și urmărește povestea lui Scout Finch, "
        "o fetiță care crește într-o comunitate marcată de prejudecăți rasiale. "
        "Tatăl ei, Atticus Finch, este un avocat care apără un bărbat de culoare acuzat pe nedrept de viol. "
        "Romanul explorează teme precum justiția, moralitatea și empatia."
    ),
    "Pride and Prejudice": (
        "Romanul lui Jane Austen urmărește povestea lui Elizabeth Bennet, o tânără inteligentă și independentă, "
        "și a relației ei complicate cu domnul Darcy, un bărbat bogat și mândru. "
        "Pe măsură ce povestea se desfășoară, amândoi învață să-și depășească prejudecățile și să-și recunoască sentimentele. "
        "Este o explorare a claselor sociale, a căsătoriei și a iubirii."
    ),
    "Harry Potter and the Philosopher’s Stone": (
        "Harry Potter, un băiat orfan care trăiește cu mătușa și unchiul său, descoperă că este un vrăjitor în ziua "
        "în care primește o scrisoare de la Școala de Vrăjitorie Hogwarts. "
        "La școală, el face noi prieteni, descoperă secrete despre trecutul său și începe să înfrunte forțele întunecate. "
        "Este începutul unei aventuri magice pline de mister și curaj."
    ),
    "The Great Gatsby": (
        "Romanul lui F. Scott Fitzgerald explorează viața luxoasă și decadența elitei din New York în anii 1920. "
        "Jay Gatsby, un milionar enigmatic, organizează petreceri extravagante în speranța de a-și recâștiga iubirea pierdută, "
        "Daisy Buchanan. Povestea este narată de Nick Carraway, care devine martor la ascensiunea și căderea lui Gatsby. "
        "Este o reflecție asupra visului american și a superficialității societății."
    ),
    "The Lord of the Rings: The Fellowship of the Ring": (
        "În acest prim volum al trilogiei, Frodo Baggins, un hobbit tânăr, primește misiunea de a distruge un inel puternic "
        "care ar putea aduce distrugerea lumii. Împreună cu un grup divers de aliați, el pornește într-o călătorie periculoasă prin pământuri necunoscute. "
        "Povestea este plină de aventuri, prietenii și lupte epice între bine și rău."
    ),
    "The Catcher in the Rye": (
        "Romanul lui J.D. Salinger urmărește povestea lui Holden Caulfield, un adolescent rebel care se simte alienat de lumea adulților. "
        "După ce este exmatriculat de la școală, el petrece câteva zile în New York, încercând să găsească sens și conexiune. "
        "Este o explorare a confuziei și frământărilor specifice adolescenței."
    ),
    "Brave New World": (
        "Romanul lui Aldous Huxley prezintă o societate futuristă în care oamenii sunt creați și condiționați pentru a se conforma unui sistem rigid. "
        "Libertatea individuală este sacrificată în favoarea stabilității sociale, iar emoțiile și relațiile autentice sunt suprimate. "
        "Povestea urmărește personajul Bernard Marx, care începe să pună la îndoială valorile societății în care trăiește."
    ),
    "Moby-Dick": (
        "Romanul lui Herman Melville spune povestea căpitanului Ahab, care este obsedat de vânătoarea unei balene albe gigante numită Moby Dick."
    )
    # Add more titles as needed
}

def get_summary_by_title(title: str) -> str:
    return book_summaries_dict.get(title, "Rezumatul nu este disponibil pentru acest titlu.")