package dev.personnel.core;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

/** How the offline marker treats real-looking answers. */
class GraderTest {
    private static final Content CONTENT = ContentTest.load();

    private static Grader.Result check(String id, String answer) {
        Content.Challenge c = CONTENT.byId(id);
        assertNotNull(c, id);
        return Grader.check(answer, c, CONTENT);
    }

    @Test
    void acceptsOwnWordsAndSpellings() {
        assertTrue(check("pm_def", "an ongoing process of measuring and developing how people perform, lined up with the company's strategy").ok());
        assertTrue(check("el_deep", "you try to genuinely feel the emotion you're meant to show").ok());
        assertTrue(check("el_def", "managing your emotions to put on a display for customers, which you're paid for").ok());
        assertTrue(check("gl_def", "economic integration across the world").ok());
        assertTrue(check("gl_def", "international economic integration, i.e. globalization").ok());
        assertTrue(check("me_beh", "behavioral").ok());
        assertTrue(check("me_beh", "behavioural").ok());
    }

    @Test
    void forgivesTyposButNotOtherTerms() {
        Grader.Result r = check("st_geo", "geocentirc");
        assertEquals(Grader.Verdict.TYPO, r.verdict());
        assertEquals("geocentric", r.fixes().get(0).meant());
        assertEquals(Grader.Verdict.TYPO, check("smart_m", "measurabel").verdict());
    }

    @Test
    void otherCourseTermsAreNotTypos() {
        assertFalse(check("st_poly", "ethnocentric").ok());
        assertFalse(check("st_ethno", "geocentric").ok());
        assertFalse(check("el_surface_id", "deep acting").ok());
    }

    @Test
    void trapsExplainTheMixUp() {
        Grader.Result r = check("st_ethno", "polycentric");
        assertFalse(r.ok());
        assertNotNull(r.trap());
        assertTrue(r.trap().why.contains("Polycentric"));
        assertNotNull(check("prp_subj", "merit based").trap());
    }

    @Test
    void hedgingBetweenTwoTermsFails() {
        assertFalse(check("el_surface_id", "surface or deep acting").ok());
        assertFalse(check("st_id_geo", "geocentric or polycentric").ok());
    }

    @Test
    void negatedTermsDontCount() {
        assertTrue(check("st_id_geo", "geocentric, not polycentric").ok());
        assertFalse(check("st_geo", "not geocentric").ok());
        assertTrue(check("el_deep_id", "deep acting rather than surface acting").ok());
    }

    @Test
    void multiIdeaAnswersNeedEnoughIdeas() {
        Grader.Result r = check("ap_keeper_q", "would we fight for them");
        assertFalse(r.ok());
        assertEquals(1, r.count());
        assertTrue(check("ap_keeper_q", "if they left tomorrow, would we fight to keep them").ok());
    }

    @Test
    void orderMatters() {
        assertTrue(check("smart_all", "specific measurable attainable relevant timely").ok());
        assertFalse(check("smart_all", "measurable specific attainable relevant timely").ok());
        assertTrue(check("smart_all", "specific, measurable, achievable, relevant, time-bound").ok());
    }

    @Test
    void namesOtherTermsUsedInAWrongAnswer() {
        Grader.Result r = check("al_lookism", "surface acting");
        assertFalse(r.ok());
        assertTrue(r.mixed().stream().anyMatch(t -> t.id.equals("surface")));
    }

    @Test
    void clozeIsMarkedInContext() {
        Content.Challenge c = CONTENT.byId("smart_t");
        assertTrue(Grader.check("timely", c, CONTENT, true).ok());
        assertFalse(Grader.check("tough", c, CONTENT, true).ok());
    }
}
